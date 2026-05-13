import { useEffect, useState } from "react"
import axios from "axios"

function ViolationTable() {

    const [violations, setViolations] = useState([])

    useEffect(() => {

        fetchViolations()

    }, [])

    const fetchViolations = async () => {

        try {

            const response = await axios.get(
                "http://127.0.0.1:8000/violations"
            )

            setViolations(response.data)

        } catch (error) {

            console.error(
                "Error fetching violations:",
                error
            )
        }
    }

    return (

        <div>

            <h2>Violation Records</h2>

            <table border="1" cellPadding="10">

                <thead>

                    <tr>
                        <th>ID</th>
                        <th>Violation</th>
                        <th>Vehicle ID</th>
                        <th>Confidence</th>
                        <th>Timestamp</th>
                        <th>Evidence</th>
                    </tr>

                </thead>

                <tbody>

                    {violations.map((violation) => (

                        <tr key={violation.id}>

                            <td>{violation.id}</td>

                            <td>
                                {violation.violation_type}
                            </td>

                            <td>
                                {violation.vehicle_id}
                            </td>

                            <td>
                                {violation.confidence}
                            </td>

                            <td>
                                {violation.timestamp}
                            </td>

                            <td>

                                <img
                                    src={
                                        `http://127.0.0.1:8000/${violation.image_path}`
                                    }
                                    alt="evidence"
                                    width="200"
                                />

                            </td>

                        </tr>

                    ))}

                </tbody>

            </table>

        </div>
    )
}

export default ViolationTable