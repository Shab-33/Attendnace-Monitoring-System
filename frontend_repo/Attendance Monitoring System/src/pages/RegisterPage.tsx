import { useState } from "react"
import Button from "@/components/button"

export default function RegisterPage(){
    const [isClicked, setClicked] = useState(false);
    const [hasError, setHasError] = useState(false);

    async function recordAttendance(){
        setClicked(false)
        setHasError(false)

        try{
            const response = await fetch("/api/sessions/5/attendance", {
                method: "POST",
            })

            // fetch does not throw on 404, 405 or 500, so check the status ourselves
            if(!response.ok){
                throw new Error(`Request failed with status ${response.status}`)
            }

            setClicked(true)
        } catch(error){
            console.error(error)
            setHasError(true)
        }
    }

    return(
        <div>
            <Button onClick={recordAttendance} />
            {isClicked && <span>Attendance recorded!</span>}
            {hasError && <span>Could not record attendance.</span>}
        </div>
    )
}
