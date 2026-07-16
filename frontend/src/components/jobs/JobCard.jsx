import {
    MapPin,
    CalendarDays,
    Briefcase,
    Target,
    ExternalLink,
} from "lucide-react";
import { useMutation, useQueryClient } from "@tanstack/react-query";
import api from "../../services/api";
import StatusDropdown from "./StatusDropdown";

export default function JobCard({ job, onView }) {
    const queryClient = useQueryClient();
    const mutation = useMutation({
        mutationFn: async (status) => {
            await api.patch(`/jobs/${job.id}/status`, {
                status,
            });
        },
        onSuccess: () => {
            queryClient.invalidateQueries({
                queryKey: ["jobs"],
            });
        },
    });
    const getMatchColor = (score) => {
        if (score >= 85) return "text-green-400";
        if (score >= 70) return "text-yellow-400";
        return "text-red-400";
    };

    return (
        <div className="rounded-2xl border border-zinc-800 bg-zinc-900 p-6 transition hover:border-blue-500">
            <div className="flex items-start justify-between">
                <div>
                    <h2 className="text-2xl font-bold">
                        {job.company}
                    </h2>
                    <p className="mt-1 text-zinc-400">
                        {job.role}
                    </p>
                </div>
            </div>
            <div className="mt-6 space-y-3 text-sm text-zinc-400">
                <div className="flex items-center gap-2">
                    <MapPin size={16} />
                    {job.location}
                </div>
                <div className="flex items-center gap-2">
                    <Briefcase size={16} />
                    Batch {job.batch}
                </div>
                <div className="flex items-center gap-2">
                    <CalendarDays size={16} />
                    {job.deadline}
                </div>
            </div>
            <div className="mt-6 rounded-xl bg-zinc-800 p-4">
                <div className="flex items-center gap-2">
                    <Target
                        size={18}
                        className={getMatchColor(job.match_score)}
                    />
                    <span
                        className={`font-semibold ${getMatchColor(job.match_score)}`}
                    >
                        Resume Match : {job.match_score}%
                    </span>
                </div>
                <p className="mt-2 text-sm text-zinc-400">
                    {job.match_reason || "No analysis available."}
                </p>
            </div>
            <div className="mt-6">
                <label className="mb-2 block text-sm text-zinc-400">
                    Application Status
                </label>
                <StatusDropdown
                    value={job.status}
                    disabled={mutation.isPending}
                    onChange={(status) => mutation.mutate(status)}
                />
            </div>
            <div className="mt-6 flex gap-3">
                <button
                    onClick={() => onView(job)}
                    className="flex-1 rounded-lg bg-blue-600 py-2 font-medium hover:bg-blue-700"
                >
                    View Details
                </button>
                <a
                    href={job.apply_link}
                    target="_blank"
                    rel="noreferrer"
                    className="flex flex-1 items-center justify-center gap-2 rounded-lg border border-zinc-700 py-2 hover:bg-zinc-800"
                >
                    Apply
                    <ExternalLink size={16} />
                </a>
            </div>
        </div>
    );
}