import { v4 as uuid } from "uuid";

const KEY = "civic-session-id";

export function getSessionId(): string {

    let id = localStorage.getItem(KEY);

    if (!id) {

        id = uuid();

        localStorage.setItem(
            KEY,
            id
        );
    }

    return id;
}