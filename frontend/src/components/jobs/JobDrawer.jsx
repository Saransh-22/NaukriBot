import {
    X,
    MapPin,
    CalendarDays,
    GraduationCap,
    Globe,
    Briefcase,
    Building2,
    IndianRupee,
    Target,
    CheckCircle2,
} from "lucide-react";

export default function JobDrawer({ job, open, onClose }) {
    if (!open || !job) return null;
    const Item = ({ label, value }) => (
        <div className="rounded-lg bg-zinc-800 p-3">
            <p className="text-xs uppercase tracking-wide text-zinc-400">
                {label}
            </p>
            <p className="mt-1 text-white">
                {value || "Not Specified"}
            </p>
        </div>
    );

    return (
        <>
            <div
                onClick={onClose}
                className="fixed inset-0 z-40 bg-black/60"
            />
            <div className="fixed right-0 top-0 z-50 h-screen w-[520px] overflow-y-auto border-l border-zinc-800 bg-zinc-900 p-6">
                <div className="flex items-start justify-between">
                    <div>
                        <h2 className="text-3xl font-bold">
                            {job.company}
                        </h2>
                        <p className="mt-2 text-lg text-blue-400">
                            {job.role}
                        </p>
                    </div>
                    <button onClick={onClose}>
                        <X />
                    </button>
                </div>
                <div className="mt-6 rounded-xl border border-green-700 bg-green-900/20 p-4">
                    <div className="flex items-center gap-2">
                        <Target
                            className="text-green-400"
                            size={20}
                        />
                        <span className="text-lg font-semibold text-green-400">
                            Resume Match : {job.match_score}%
                        </span>
                    </div>
                    <p className="mt-2 text-sm text-zinc-300">
                        {job.match_reason || "No AI analysis available."}
                    </p>
                </div>
                <div className="mt-8 grid gap-3">
                    <Item
                        label="Job Type"
                        value={job.job_type}
                    />
                    <Item
                        label="Location"
                        value={job.location}
                    />
                    <Item
                        label="Batch"
                        value={job.batch}
                    />
                    <Item
                        label="Deadline"
                        value={job.deadline}
                    />
                </div>
                <h3 className="mt-8 mb-3 text-xl font-semibold">
                    Eligibility
                </h3>
                <div className="grid gap-3">
                    <Item
                        label="Degrees"
                        value={job.degrees}
                    />
                    <Item
                        label="Branches"
                        value={job.branches}
                    />
                    <Item
                        label="CGPA"
                        value={job.cgpa}
                    />
                </div>
                <h3 className="mt-8 mb-3 text-xl font-semibold">
                    Internship Details
                </h3>
                <div className="grid gap-3">
                    <Item
                        label="Duration"
                        value={job.internship_duration}
                    />
                    <Item
                        label="Stipend"
                        value={job.internship_stipend}
                    />
                    <Item
                        label="FTE Salary"
                        value={job.fte_salary}
                    />
                </div>
                <h3 className="mt-8 mb-3 text-xl font-semibold">
                    Hiring Process
                </h3>
                <div className="grid gap-3">
                    <Item
                        label="Selection Process"
                        value={job.selection_process}
                    />
                    <Item
                        label="Skills"
                        value={job.skills}
                    />
                    <Item
                        label="Company Type"
                        value={job.company_type}
                    />
                </div>
                {job.website && (
                    <a
                        href={job.website}
                        target="_blank"
                        rel="noreferrer"
                        className="mt-8 flex items-center gap-2 text-blue-400 hover:text-blue-300"
                    >
                        <Globe size={18} />
                        Visit Company Website
                    </a>
                )}
                <a
                    href={job.apply_link}
                    target="_blank"
                    rel="noreferrer"
                    className="mt-8 flex items-center justify-center rounded-xl bg-blue-600 py-3 font-semibold transition hover:bg-blue-700"
                >
                    Apply Now
                </a>
            </div>
        </>
    );

}