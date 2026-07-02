from fastapi import (
    APIRouter,
    File,
    Form,
    HTTPException,
    UploadFile,
)


from app.graph.graph import graph
from app.graph.state import (ChatState,create_initial_state,)
from app.graph.steps import ConversationStep
from app.repositories.conversation_repository import (ConversationRepository,)
from app.repositories.complaint_repository import (ComplaintRepository,)
from app.services.complaint_service import create_complaint
from app.services.upload_service import save_image
from app.dependencies import DbSession
from app.logging import get_logger

from models.complaint import Complaint

from schemas.chat import (ChatRequest,ChatResponse,)
from schemas.complaint import (ComplaintCreate,ComplaintResponse,)
from schemas.upload import UploadResponse

from typing import cast


logger = get_logger(__name__)

router = APIRouter(
    prefix="/api",
    tags=["Complaints"],
)

conversation_repository = ConversationRepository()


# ---------------------------------------------------------
# Create Complaint
# ---------------------------------------------------------
@router.post(
    "/complaints",
    response_model=ComplaintResponse,
)
def create_complaint_endpoint(
    complaint: ComplaintCreate,
    db: DbSession,
):

    repository = ComplaintRepository(db)

    new_complaint = Complaint(
        category=complaint.category,
        description=complaint.description,
        image_path=complaint.image_path,
        latitude=complaint.latitude,
        longitude=complaint.longitude,
    )

    return repository.create(
        new_complaint,
    )



# ---------------------------------------------------------
# Get All Complaints
# ---------------------------------------------------------
@router.get(
    "/complaints",
    response_model=list[ComplaintResponse],
)
def get_all_complaints(
    db: DbSession,
):

    repository = ComplaintRepository(db)

    return repository.get_all()



# ---------------------------------------------------------
# Get Complaint By ID
# ---------------------------------------------------------
@router.get(
    "/complaints/{complaint_id}",
    response_model=ComplaintResponse,
)
def get_complaint(
    complaint_id: int,
    db: DbSession,
):

    repository = ComplaintRepository(db)

    complaint = repository.get_by_id(
        complaint_id,
    )

    if complaint is None:

        raise HTTPException(
            status_code=404,
            detail="Complaint not found.",
        )

    return complaint


# ---------------------------------------------------------
# Upload Image
# ---------------------------------------------------------

@router.post(
    "/upload",
    response_model=UploadResponse,
)
async def upload_image(
    session_id: str = Form(...),
    file: UploadFile = File(...),
):
    """
    Upload an image and attach it to the active conversation.
    """

    upload_result = await save_image(file)

    state = conversation_repository.get(
        session_id,
    )

    if state is None:

        raise HTTPException(
            status_code=404,
            detail="Conversation not found.",
        )

    state["image_path"] = upload_result["file_name"]

    state["current_step"] = (
        ConversationStep.AWAITING_LOCATION.value
    )

    conversation_repository.save(
        session_id,
        state,
    )

    return UploadResponse(
        message="Image uploaded successfully.",
        file_name=upload_result["file_name"],
        file_path=upload_result["file_path"],
        next_step=ConversationStep.AWAITING_LOCATION.value,
        chat_response=(
            "Image received.\n\n"
            "Please provide your latitude and longitude.\n\n"
            "Example:\n"
            "22.5726,88.3639"
        ),
    )


# ---------------------------------------------------------
# Chat
# ---------------------------------------------------------

@router.post(
    "/chat",
    response_model=ChatResponse,
)
def chat(
    request: ChatRequest,
    db: DbSession,
):
    """
    Process a citizen's message.
    """

    logger.info(
        "Chat request received for session %s",
        request.session_id,
    )

    state = conversation_repository.get(
        request.session_id,
    )

    if state is None:

        state = create_initial_state(
            session_id=request.session_id,
            message=request.message,
        )

    else:

        state["message"] = request.message

    updated_state = cast(
        ChatState,
        graph.invoke(state),
    )

    conversation_repository.save(
        request.session_id,
        updated_state,
    )

    if updated_state["complaint_complete"]:

        complaint = create_complaint(
            db=db,
            state=updated_state,
        )

        conversation_repository.delete(
            request.session_id,
        )

        return ChatResponse(
            response=updated_state["response"],
            current_step="completed",
            complaint_complete=True,
            category=updated_state["category"],
            complaint_id=cast(
                int,
                complaint.id,
            ),
        )

    return ChatResponse(
        response=updated_state["response"],
        current_step=updated_state["current_step"],
        complaint_complete=updated_state["complaint_complete"],
        category=updated_state["category"],
        complaint_id=None,
    )