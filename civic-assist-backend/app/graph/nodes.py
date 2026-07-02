from app.graph.state import (ChatState,get_next_step,)
from app.graph.steps import ConversationStep
from app.services.classifier_service import analyze_user_message



# =====================================================================
# CONFIGURATION
# =====================================================================

MAX_HISTORY = 10

# =====================================================================
# SECTION 1 - CONVERSATION HISTORY
# =====================================================================
def add_to_history(state: ChatState, role: str, content: str) -> None:
    """
    Add a message to the conversation history while keeping
    only the latest MAX_HISTORY messages.
    """

    state["history"].append(
        {
            "role": role,
            "content": content,
        }
    )

    state["history"] = state["history"][-MAX_HISTORY:]


# =====================================================================
# SECTION 2 - STATE MERGING
# =====================================================================
def merge_analysis(state: ChatState, analysis) -> None:
    """
    Merge newly extracted information into the existing state.

    Existing values are preserved unless the LLM extracted
    a newer value.

    This function is intentionally centralized so future
    fields can be added without modifying the workflow.
    """

    if analysis.intent:
        state["intent"] = analysis.intent

    if analysis.category:
        state["category"] = analysis.category

    if analysis.description:
        state["description"] = analysis.description

    if analysis.text_location:
        state["text_location"] = analysis.text_location

    if analysis.latitude is not None:
        state["latitude"] = analysis.latitude

    if analysis.longitude is not None:
        state["longitude"] = analysis.longitude


# =====================================================================
# SECTION 3 - ANALYZE & MERGE
# =====================================================================
def analyze_and_merge(
    state: ChatState,
    message: str,
):
    """
    Analyze the latest user message using the LLM and merge
    all extracted information into the conversation state.
    """

    analysis = analyze_user_message(
        message=message,
        history=state["history"],
    )

    merge_analysis(
        state,
        analysis,
    )

    return analysis


# =====================================================================
# SECTION 4 - STANDARD SUCCESS RESPONSE
# =====================================================================
def build_completion_response() -> str:
    """
    Standard response shown when the complaint
    is ready to be submitted.
    """

    return (
        "Perfect! I have all the information I need.\n\n"
        "Submitting your complaint..."
    )


# =====================================================================
# SECTION 5 - COMPLETE COMPLAINT
# =====================================================================
def complete_complaint(state: ChatState) -> ChatState:
    """
    Marks the complaint as complete and prepares the final
    assistant response.
    """

    state["complaint_complete"] = True
    state["current_step"] = ConversationStep.COMPLETE.value

    assistant_reply = build_completion_response()

    state["response"] = assistant_reply

    add_to_history(
        state,
        "assistant",
        assistant_reply,
    )

    return state



# =====================================================================
# SECTION 6 - MAIN WORKFLOW
# =====================================================================
def process_message(state: ChatState) -> ChatState:
    """
    Main LangGraph workflow node.
    Every user message passes through this function.
    
    Responsibilities:
    1. Conversation
    2. Complaint Detection
    3. Field Extraction
    4. Intelligent Field Merge
    5. Dynamic Workflow Routing
    """

    message = state["message"].strip()
    current_step = state["current_step"]

    # =================================================================
    # SECTION 7 - CONVERSATION STAGE
    # =================================================================
    if current_step == ConversationStep.CONVERSATION.value:
        
        add_to_history(state,"user",message,)

        analysis = analyze_and_merge(state,message,)

        
        # -------------------------------------------------------------
        # Normal conversation
        # -------------------------------------------------------------

        if analysis.intent == "conversation":
            state["response"] = analysis.reply
            add_to_history(state,"assistant",analysis.reply,)
            return state

        # -------------------------------------------------------------
        # Complaint detected
        # -------------------------------------------------------------

        next_step = get_next_step(state)
        state["current_step"] = next_step

        # -------------------------------------------------------------
        # Image Required
        # -------------------------------------------------------------
        if next_step == ConversationStep.AWAITING_IMAGE.value:
            assistant_reply = (
                f"{analysis.reply}\n\n"
                f"I've identified the complaint category as "
                f"'{state['category']}'.\n\n"
                "Please upload an image of the issue.")
            
        # -------------------------------------------------------------
        # Location Required
        # -------------------------------------------------------------
        elif next_step == ConversationStep.AWAITING_LOCATION.value:
            assistant_reply = (
                f"{analysis.reply}\n\n"
                "Please share the location of the issue.\n\n"
                "You can send either:\n\n"
                "• GPS Coordinates\n"
                "Example: 26.6926,88.4161\n\n"
                "OR\n\n"
                "• Nearby Landmark\n"
                "Example: Near City Hospital"
            )
        
        # -------------------------------------------------------------
        # Description Required
        # -------------------------------------------------------------
        elif next_step == ConversationStep.AWAITING_DESCRIPTION.value:
            assistant_reply = (
                f"{analysis.reply}\n\n"
                "Please provide a short description of the issue."
            )
        
        # -------------------------------------------------------------
        # Complaint already complete
        # -------------------------------------------------------------
        else:
            return complete_complaint(state)
        

        state["response"] = assistant_reply

        add_to_history(
                state,
                "assistant",
                assistant_reply,
            )

        return state

    # =================================================================
    # SECTION 8 - AWAITING IMAGE
    # =================================================================
    if current_step == ConversationStep.AWAITING_IMAGE.value:

        add_to_history(
            state,
            "user",
            message,
        )

        # The frontend sends the uploaded image path.
        state["image_path"] = message

        next_step = get_next_step(state)
        state["current_step"] = next_step

        if next_step == ConversationStep.AWAITING_LOCATION.value:

            assistant_reply = (
                "Image received successfully.\n\n"
                "Now please share the location.\n\n"
                "You can send either:\n\n"
                "• GPS coordinates\n"
                "26.6926,88.4161\n\n"
                "OR\n\n"
                "• Nearby landmark."
            )

        elif next_step == ConversationStep.AWAITING_DESCRIPTION.value:

            assistant_reply = (
                "Image received.\n\n"
                "Please provide a short description of the issue."
            )

        else:
            return complete_complaint(state)
        

        state["response"] = assistant_reply

        add_to_history(
            state,
            "assistant",
            assistant_reply,
        )

        return state
    

    # =================================================================
    # SECTION 9 - AWAITING LOCATION
    # =================================================================
    if current_step == ConversationStep.AWAITING_LOCATION.value:

        add_to_history(
            state,
            "user",
            message,
        )

        analyze_and_merge(
            state,
            message,
        )

        if (
            state["latitude"] is None
            and state["longitude"] is None
            and not state["text_location"]
        ):

            assistant_reply = (
                "I couldn't determine the location.\n\n"
                "Please send either:\n\n"
                "• GPS coordinates\n"
                "26.6926,88.4161\n\n"
                "OR\n\n"
                "• Nearby landmark."
            )

            state["response"] = assistant_reply

            add_to_history(
                state,
                "assistant",
                assistant_reply,
            )

            return state

        next_step = get_next_step(state)

        state["current_step"] = next_step

        if next_step == ConversationStep.AWAITING_DESCRIPTION.value:

            assistant_reply = (
                "Location received.\n\n"
                "Please provide a short description."
            )

            state["response"] = assistant_reply

            add_to_history(
                state,
                "assistant",
                assistant_reply,
            )

            return state

        else:
            return complete_complaint(state)
        


    # =================================================================
    # SECTION 10 - AWAITING DESCRIPTION
    # =================================================================
    if current_step == ConversationStep.AWAITING_DESCRIPTION.value:

        add_to_history(
            state,
            "user",
            message,
        )

        analyze_and_merge(
            state,
            message,
        )

        if not state["description"]:
            state["description"] = message


        return complete_complaint(state)
        

    # =================================================================
    # SECTION 11 - COMPLETED
    # =================================================================
    if current_step == ConversationStep.COMPLETE.value:

        assistant_reply = (
            "Your complaint has already been submitted."
        )

        state["response"] = assistant_reply

        add_to_history(
            state,
            "assistant",
            assistant_reply,
        )

        return state

    # =================================================================
    # SECTION 12 - FALLBACK
    # =================================================================
    state["response"] = (
        "Unexpected conversation state."
    )

    return state


