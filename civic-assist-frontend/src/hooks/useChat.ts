import { useState } from "react";

import { sendMessage } from "../services/chatService";
import { uploadImage } from "../services/uploadService";
import { getCurrentLocation } from "../services/locationService";
import { getSessionId } from "../services/session";

import type { ChatMessage, ComplaintSummaryState } from "../types/chat";

export function useChat() {
    const [messages, setMessages] = useState<ChatMessage[]>([
        {
            id: 1,
            sender: "assistant",
            text: "Hello! Tell me about the issue you're facing."
        }
    ]);

    const [loading, setLoading] = useState(false);

    const [summary, setSummary] = useState<ComplaintSummaryState>({
        category: "",
        complaintId: undefined,
        currentStep: "",
        completed: false
    });

    async function send(text: string) {
        const userMessage: ChatMessage = {
            id: Date.now(),
            sender: "user",
            text
        };

        const typingId = Date.now() + 1;

        setMessages((prev) => [
            ...prev,
            userMessage,
            {
                id: typingId,
                sender: "assistant",
                text: "",
                isTyping: true
            }
        ]);

        setLoading(true);

        try {
            const response = await sendMessage({
                session_id: getSessionId(),
                message: text
            });

            setSummary({
                category: response.category,
                complaintId: response.complaint_id,
                currentStep: response.current_step,
                completed: response.complaint_complete
            });

            setMessages((prev) =>
                prev.map((msg) =>
                    msg.id === typingId
                        ? {
                              ...msg,
                              text: response.response,
                              isTyping: false
                          }
                        : msg
                )
            );
        } catch (error) {
            console.error(error);

            setMessages((prev) =>
                prev.map((msg) =>
                    msg.id === typingId
                        ? {
                              ...msg,
                              text: "Unable to connect to the server.",
                              isTyping: false
                          }
                        : msg
                )
            );
        } finally {
            setLoading(false);
        }
    }

    async function upload(file: File) {
        setLoading(true);

        try {
            const preview = URL.createObjectURL(file);

            setMessages((prev) => [
                ...prev,
                {
                    id: Date.now(),
                    sender: "user",
                    text: "",
                    image: preview
                }
            ]);

            const uploaded = await uploadImage(getSessionId(), file);

            await send(uploaded.file_name);
        } catch (error) {
            console.error(error);

            setMessages((prev) => [
                ...prev,
                {
                    id: Date.now(),
                    sender: "assistant",
                    text: "Image upload failed."
                }
            ]);
        } finally {
            setLoading(false);
        }
    }

    async function shareLocation() {
        try {
            const location = await getCurrentLocation();

            // Backend expects: latitude,longitude
            const message = `${location.latitude},${location.longitude}`;

            await send(message);
        } catch (error) {
            console.error(error);

            setMessages((prev) => [
                ...prev,
                {
                    id: Date.now(),
                    sender: "assistant",
                    text: "Unable to fetch your location."
                }
            ]);
        }
    }

    return {
        messages,
        loading,
        summary,
        send,
        upload,
        shareLocation
    };
}