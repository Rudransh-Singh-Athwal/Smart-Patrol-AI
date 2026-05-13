import { useEffect, useMemo, useState } from "react"
import axios from "axios"

import {
    BarChart,
    Bar,
    XAxis,
    YAxis,
    Tooltip,
    ResponsiveContainer,
    PieChart,
    Pie,
    Cell
} from "recharts"

function ViolationTable() {

    const [violations, setViolations] = useState([])

    const [search, setSearch] = useState("")

    const [selectedViolation, setSelectedViolation] =
        useState("ALL")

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

            console.error(error)
        }
    }

    const filteredViolations = useMemo(() => {

        return violations.filter((violation) => {

            const matchesSearch =
                violation.violation_type
                    .toLowerCase()
                    .includes(search.toLowerCase())

            const matchesFilter =
                selectedViolation === "ALL"
                ||
                violation.violation_type ===
                selectedViolation

            return matchesSearch && matchesFilter
        })

    }, [violations, search, selectedViolation])

    const violationStats = useMemo(() => {

        const counts = {}

        violations.forEach((violation) => {

            counts[violation.violation_type] =
                (counts[violation.violation_type] || 0)
                + 1
        })

        return Object.keys(counts).map((key) => ({
            name: key,
            count: counts[key]
        }))

    }, [violations])

    const totalViolations = violations.length

    const redLightCount = violations.filter(
        v => v.violation_type === "RED_LIGHT"
    ).length

    const wrongLaneCount = violations.filter(
        v => v.violation_type === "WRONG_LANE"
    ).length

    const helmetCount = violations.filter(
        v => v.violation_type === "NO_HELMET"
    ).length

    return (

        <div className="min-h-screen bg-black text-white p-6">

            <h1 className="text-4xl font-bold mb-8">
                Smart Patrol AI Dashboard
            </h1>

            {/* ===================== */}
            {/* COUNTER CARDS */}
            {/* ===================== */}

            <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">

                <div className="bg-zinc-900 rounded-2xl p-6">
                    <h2 className="text-zinc-400">
                        Total Violations
                    </h2>

                    <p className="text-4xl font-bold">
                        {totalViolations}
                    </p>
                </div>

                <div className="bg-zinc-900 rounded-2xl p-6">
                    <h2 className="text-zinc-400">
                        Red Light
                    </h2>

                    <p className="text-4xl font-bold text-red-500">
                        {redLightCount}
                    </p>
                </div>

                <div className="bg-zinc-900 rounded-2xl p-6">
                    <h2 className="text-zinc-400">
                        Wrong Lane
                    </h2>

                    <p className="text-4xl font-bold text-pink-400">
                        {wrongLaneCount}
                    </p>
                </div>

                <div className="bg-zinc-900 rounded-2xl p-6">
                    <h2 className="text-zinc-400">
                        No Helmet
                    </h2>

                    <p className="text-4xl font-bold text-yellow-400">
                        {helmetCount}
                    </p>
                </div>

            </div>

            {/* ===================== */}
            {/* FILTERS */}
            {/* ===================== */}

            <div className="flex flex-col md:flex-row gap-4 mb-8">

                <input
                    type="text"
                    placeholder="Search violations..."
                    className="
                        bg-zinc-900
                        p-3
                        rounded-xl
                        border
                        border-zinc-700
                        w-full
                    "
                    value={search}
                    onChange={(e) =>
                        setSearch(e.target.value)
                    }
                />

                <select
                    className="
                        bg-zinc-900
                        p-3
                        rounded-xl
                        border
                        border-zinc-700
                    "
                    value={selectedViolation}
                    onChange={(e) =>
                        setSelectedViolation(
                            e.target.value
                        )
                    }
                >

                    <option value="ALL">
                        ALL
                    </option>

                    <option value="RED_LIGHT">
                        RED_LIGHT
                    </option>

                    <option value="WRONG_LANE">
                        WRONG_LANE
                    </option>

                    <option value="NO_HELMET">
                        NO_HELMET
                    </option>

                    <option value="TRIPLE_RIDING">
                        TRIPLE_RIDING
                    </option>

                </select>

            </div>

            {/* ===================== */}
            {/* CHARTS */}
            {/* ===================== */}

            <div className="
                grid
                grid-cols-1
                lg:grid-cols-2
                gap-8
                mb-8
            ">

                <div className="
                    bg-zinc-900
                    rounded-2xl
                    p-6
                    h-[400px]
                ">

                    <h2 className="text-2xl mb-4">
                        Violation Analytics
                    </h2>

                    <ResponsiveContainer
                        width="100%"
                        height="100%"
                    >

                        <BarChart data={violationStats}>

                            <XAxis dataKey="name" />

                            <YAxis />

                            <Tooltip />

                            <Bar dataKey="count" />

                        </BarChart>

                    </ResponsiveContainer>

                </div>

                <div className="
                    bg-zinc-900
                    rounded-2xl
                    p-6
                    h-[400px]
                ">

                    <h2 className="text-2xl mb-4">
                        Violation Distribution
                    </h2>

                    <ResponsiveContainer
                        width="100%"
                        height="100%"
                    >

                        <PieChart>

                            <Pie
                                data={violationStats}
                                dataKey="count"
                                nameKey="name"
                                outerRadius={120}
                            >

                                {
                                    violationStats.map(
                                        (_, index) => (

                                        <Cell
                                            key={index}
                                        />
                                    ))
                                }

                            </Pie>

                            <Tooltip />

                        </PieChart>

                    </ResponsiveContainer>

                </div>

            </div>

            {/* ===================== */}
            {/* TABLE */}
            {/* ===================== */}

            <div className="
                bg-zinc-900
                rounded-2xl
                p-6
                overflow-auto
            ">

                <table className="w-full">

                    <thead>

                        <tr className="
                            border-b
                            border-zinc-700
                        ">

                            <th className="p-4 text-left">
                                ID
                            </th>

                            <th className="p-4 text-left">
                                Type
                            </th>

                            <th className="p-4 text-left">
                                Vehicle
                            </th>

                            <th className="p-4 text-left">
                                Confidence
                            </th>

                            <th className="p-4 text-left">
                                Timestamp
                            </th>

                            <th className="p-4 text-left">
                                Evidence
                            </th>

                        </tr>

                    </thead>

                    <tbody>

                        {filteredViolations.map(
                            (violation) => (

                            <tr
                                key={violation.id}
                                className="
                                    border-b
                                    border-zinc-800
                                "
                            >

                                <td className="p-4">
                                    {violation.id}
                                </td>

                                <td className="p-4">
                                    {
                                        violation
                                        .violation_type
                                    }
                                </td>

                                <td className="p-4">
                                    {
                                        violation
                                        .vehicle_id
                                    }
                                </td>

                                <td className="p-4">
                                    {
                                        violation
                                        .confidence
                                    }
                                </td>

                                <td className="p-4">
                                    {
                                        violation
                                        .timestamp
                                    }
                                </td>

                                <td className="p-4">

                                    <img
                                        src={
                                            `http://127.0.0.1:8000/${violation.image_path}`
                                        }
                                        alt="evidence"
                                        className="
                                            w-40
                                            rounded-xl
                                        "
                                    />

                                </td>

                            </tr>

                        ))}

                    </tbody>

                </table>

            </div>

        </div>
    )
}

export default ViolationTable