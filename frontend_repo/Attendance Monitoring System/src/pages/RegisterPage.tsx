import { useState } from "react"
import Button from "@/components/button"

// The JSON that Flask sends back
interface ApiResponse {
    message: string
    session_id?: number
}

// Only used when Flask sends no readable message, e.g. it is not running
const FALLBACK_ERROR = "Could not record attendance."

export default function RegisterPage(){
    const [code, setCode] = useState("");
    const [message, setMessage] = useState("");
    const [hasError, setHasError] = useState(false);

    async function recordAttendance(){
        setMessage("")
        setHasError(false)

        try{
            const response = await fetch("/api/sessions/5/attendance", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ code }),
            })

            // Read the body before checking the status, because errors carry a message too.
            // This throws if the body is not JSON, such as Flask's default 404 page.
            const data: ApiResponse = await response.json()

            // fetch does not throw on 404, 405 or 500, so check the status ourselves
            setHasError(!response.ok)
            setMessage(data.message)
        } catch(error){
            console.error(error)
            setHasError(true)
            setMessage(FALLBACK_ERROR)
        }
    }

    return(
        <main>
            <h1>Register Attendance</h1>
            {/* A form, so pressing Enter in the box also registers */}
            <form
                onSubmit={(event) => {
                    event.preventDefault() // stop the browser reloading the page
                    recordAttendance()
                }}
            >
                <label htmlFor="session-code">Session code</label>
                <p id="session-code-hint">Enter the 6 digits on your tutor’s screen</p>
                {/* type="text" rather than "number", so a leading 0 is kept */}
                <input
                    id="session-code"
                    type="text"
                    inputMode="numeric"
                    autoComplete="off"
                    aria-describedby="session-code-hint"
                    value={code}
                    onChange={(event) => setCode(event.target.value)}
                />
                <Button />
            </form>
            {/* Always on the page, so screen readers notice when its text changes */}
            <p role="status">{hasError ? "" : message}</p>
            {hasError && <p role="alert">{message}</p>}
        </main>
    )
}
