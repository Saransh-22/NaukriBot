import { useQuery } from "@tanstack/react-query";
import JobGrid from "../components/jobs/JobGrid";
import api from "../services/api";

export default function Jobs() {
    const {
        data: jobs = [],
        isLoading,
        error,
    } = useQuery({
        queryKey: ["jobs"],
        queryFn: async () => {
            const res = await api.get("/jobs");
            return res.data;
        },
    });
    if (isLoading)
        return (
            <div className="text-center text-white">
                Loading Jobs...
            </div>
        );
    if (error)
        return (
            <div className="text-center text-red-500">
                Failed to load jobs.
            </div>
        );
    return (
        <div className="space-y-8">
            <div className="flex items-center justify-between">
                <div>
                    <h1 className="text-3xl font-bold">
                        Placement Opportunities
                    </h1>
                    <p className="mt-2 text-zinc-400">
                        {jobs.length} Jobs Available
                    </p>
                </div>
            </div>
            <JobGrid jobs={jobs} />
        </div>
    );
}