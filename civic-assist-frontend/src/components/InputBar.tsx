import { useState } from "react";

import UploadButton from "./UploadButton";
import LocationButton from "./LocationButton";

interface Props {
    onSend: (message: string) => void;
    onUpload: (file: File) => void;
    onLocation: () => void;
    loading: boolean;
}

function InputBar({
    onSend,
    onUpload,
    onLocation,
    loading
}: Props) {

    const [message, setMessage] = useState("");

    function handleSend() {

        if (!message.trim() || loading)
            return;

        onSend(message);

        setMessage("");

    }

    return (

        <div className="border-t border-slate-200 bg-white">

            <div className="mx-auto flex max-w-4xl items-center gap-3 p-4">

                <UploadButton
                    onSelect={onUpload}
                    disabled={loading}
                />

                <LocationButton
                    onShare={onLocation}
                    disabled={loading}
                />

                <input
                    className="flex-1 rounded-full border border-slate-300 bg-slate-50 px-5 py-3 outline-none transition focus:border-blue-500 focus:bg-white"
                    placeholder="Type your message..."
                    value={message}
                    disabled={loading}
                    onChange={(e) => setMessage(e.target.value)}
                    onKeyDown={(e) => {
                        if (e.key === "Enter")
                            handleSend();
                    }}
                />

                <button
                    onClick={handleSend}
                    disabled={loading}
                    className="rounded-full bg-blue-600 px-6 py-3 font-medium text-white transition hover:bg-blue-700 disabled:opacity-50"
                >
                    Send
                </button>

            </div>

        </div>

    );

}

export default InputBar;