import { useEffect, useRef } from "react";

import Message from "./Message";

import type { ChatMessage } from "../types/chat";

interface Props {
    messages: ChatMessage[];
}

function Chat({ messages }: Props) {

    const bottomRef = useRef<HTMLDivElement>(null);

    useEffect(() => {

        bottomRef.current?.scrollIntoView({
            behavior: "smooth"
        });

    }, [messages]);

    return (

        <div className="flex-1 overflow-y-auto px-6 py-6">

            <div className="mx-auto flex max-w-4xl flex-col gap-5">

                {messages.map((message) => (

                    <Message
                        key={message.id}
                        message={message}
                    />

                ))}

                <div ref={bottomRef} />

            </div>

        </div>

    );

}

export default Chat;