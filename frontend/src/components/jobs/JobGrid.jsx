import { useState } from "react";
import JobCard from "./JobCard";
import JobDrawer from "./JobDrawer";

export default function JobGrid({ jobs }) {
    const [selectedJob, setSelectedJob] = useState(null);
    return (
        <>
            <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-3">
                {jobs.map((job) => (
                    <JobCard
                        key={job.id}
                        job={job}
                        onView={setSelectedJob}
                    />
                ))}
            </div>
            <JobDrawer
                job={selectedJob}
                open={selectedJob !== null}
                onClose={() => setSelectedJob(null)}
            />
        </>
    );
}