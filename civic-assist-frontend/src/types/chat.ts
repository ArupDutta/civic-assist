export interface ChatMessage {

    id: number;
    sender: "user" | "assistant";
    text: string;
    image?: string;
    isTyping?: boolean;

}

export interface ComplaintSummaryState {

    category?: string;
    complaintId?: number;
    currentStep?: string;
    completed?: boolean;

}