import api from "./api";

export interface ChatRequest {
    session_id: string;
    message: string;

}

export interface ChatResponse {
    response: string;
    current_step: string;
    complaint_complete: boolean;
    category?: string;
    complaint_id?: number;

}

export async function sendMessage(
    request: ChatRequest
): Promise<ChatResponse> {

    const response = await api.post<ChatResponse>(
        "/api/chat",
        request
    );

    return response.data;

}