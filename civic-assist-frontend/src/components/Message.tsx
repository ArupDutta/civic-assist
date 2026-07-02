import type { ChatMessage } from "../types/chat";

interface Props {
    message: ChatMessage;
}

function Message({ message }: Props) {

    const isUser = message.sender === "user";

    return (

        <div
            className={`flex ${
                isUser ? "justify-end" : "justify-start"
            }`}
        >

            <div
                className={`max-w-[75%] rounded-3xl px-4 py-3 shadow-sm transition-all ${
                    isUser
                        ? "rounded-br-md bg-blue-600 text-white"
                        : "rounded-bl-md border border-slate-200 bg-white text-slate-800"
                }`}
            >

                {message.image && (
                    <img
                        src={message.image}
                        alt="Uploaded"
                        className="mb-3 max-h-80 rounded-2xl object-cover"
                    />
                )}

                {message.isTyping ? (
                    <div className="flex items-center gap-1 py-1">
                        <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400"></span>
                        <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400 [animation-delay:0.15s]"></span>
                        <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400 [animation-delay:0.3s]"></span>
                    </div>
                ) : (
                    message.text && (
                        <p className="leading-6 whitespace-pre-wrap">
                            {message.text}
                        </p>
                    )
                )}

            </div>

        </div>

    );

}

export default Message;