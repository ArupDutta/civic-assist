import api from "./api";
import type { UploadResponse } from "../types/upload";

export async function uploadImage(
    sessionId: string,
    file: File
): Promise<UploadResponse> {

    const formData = new FormData();

    formData.append("session_id", sessionId);
    formData.append("file", file);

    const response = await api.post<UploadResponse>(
        "/api/upload",
        formData,
        {
            headers: {
                "Content-Type": undefined,
            },
        }
    );

    return response.data;
}