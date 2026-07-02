import Header from "./components/Header";
import Chat from "./components/Chat";
import ComplaintSummary from "./components/ComplaintSummary";
import InputBar from "./components/InputBar";

import { useChat } from "./hooks/useChat";

function App() {
    const {
        messages,
        loading,
        summary,
        send,
        upload,
        shareLocation
    } = useChat();

    return (
        <div className="flex h-screen flex-col bg-slate-100">

            <Header />

            <main className="flex flex-1 justify-center overflow-hidden">

                <div className="flex w-full max-w-5xl flex-col">

                    <Chat
                        messages={messages}
                    />

                    <ComplaintSummary
                        summary={summary}
                    />

                    <InputBar
                        loading={loading}
                        onSend={send}
                        onUpload={upload}
                        onLocation={shareLocation}
                    />

                </div>

            </main>

        </div>
    );
}

export default App;