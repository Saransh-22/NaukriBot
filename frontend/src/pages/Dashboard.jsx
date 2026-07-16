import { useQuery } from "@tanstack/react-query";
import {
    Briefcase,
    CheckCircle2,
    Clock3,
    Target,
} from "lucide-react";
import api from "../services/api";
import StatCard from "../components/cards/StatCard";

export default function Dashboard() {
    const { data: jobs = [], isLoading } = useQuery({
        queryKey: ["jobs"],
        queryFn: async () => {
            const res = await api.get("/jobs");
            return res.data;
        },
    });
    if (isLoading) {
        return (
            <h1 className="text-white text-xl">
                Loading Dashboard...
            </h1>
        );
    }
    const totalJobs = jobs.length;
    const appliedJobs = jobs.filter(
        job => job.status === "Applied"
    ).length;
    const interviewJobs = jobs.filter(
        job => job.status === "Interview"
    ).length;
    const averageMatch =
        jobs.length === 0
            ? 0
            : Math.round(
                jobs.reduce(
                    (sum, job) => sum + (job.match_score || 0),
                    0
                ) / jobs.length
            );
    const recentJobs = [...jobs]
        .sort(
            (a, b) =>
                new Date(b.created_at) -
                new Date(a.created_at)
        )
        .slice(0, 5);
    const upcomingDeadlines = [...jobs]
        .filter(job => job.deadline)
        .slice(0, 5);
    return (
        <div className="space-y-8">
            <div>
                <h1 className="text-4xl font-bold">
                    Welcome back 👋
                </h1>
                <p className="mt-2 text-zinc-400">
                    Here's your placement overview.
                </p>
            </div>
            <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">
                <StatCard
                    title="Jobs Found"
                    value={totalJobs}
                    icon={Briefcase}
                />
                <StatCard
                    title="Applied"
                    value={appliedJobs}
                    icon={CheckCircle2}
                    color="text-green-500"
                />
                <StatCard
                    title="Interviews"
                    value={interviewJobs}
                    icon={Clock3}
                    color="text-yellow-500"
                />
                <StatCard
                    title="Average Match"
                    value={`${averageMatch}%`}
                    icon={Target}
                    color="text-purple-500"
                />
            </div>
            <div className="grid gap-6 lg:grid-cols-2">
                <div className="rounded-2xl border border-zinc-800 bg-zinc-900 p-6">
                    <h2 className="mb-5 text-xl font-semibold">
                        Recent Jobs
                    </h2>
                    <div className="space-y-4">
                        {recentJobs.map(job => (
                            <JobRow
                                key={job.id}
                                company={job.company}
                                role={job.role}
                            />
                        ))}
                    </div>
                </div>
                <div className="rounded-2xl border border-zinc-800 bg-zinc-900 p-6">
                    <h2 className="mb-5 text-xl font-semibold">
                        Upcoming Deadlines
                    </h2>
                    <div className="space-y-4">
                        {upcomingDeadlines.map(job => (
                            <Deadline
                                key={job.id}
                                company={job.company}
                                day={job.deadline}
                            />
                        ))}
                    </div>
                </div>
            </div>
        </div>
    );
}

function JobRow({ company, role }) {
    return (
        <div className="flex items-center justify-between rounded-xl bg-zinc-800 p-4">
            <div>
                <h3 className="font-semibold">
                    {company}
                </h3>
                <p className="text-sm text-zinc-400">
                    {role}
                </p>
            </div>
        </div>
    );
}

function Deadline({ company, day }) {
    return (
        <div className="flex items-center justify-between rounded-xl bg-zinc-800 p-4">
            <h3>
                {company}
            </h3>
            <span className="rounded-full bg-red-500/20 px-3 py-1 text-sm text-red-400">
                {day}
            </span>
        </div>
    );
}