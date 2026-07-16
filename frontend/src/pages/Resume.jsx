import { useEffect, useRef, useState } from "react";
import { Upload, FileText, CheckCircle } from "lucide-react";
import {
    uploadResume,
    getResume,
} from "../services/resume";

export default function Resume() {
    const [file, setFile] = useState(null);
    const [uploading, setUploading] = useState(false);
    const [uploadedFile, setUploadedFile] = useState("");
    const fileInputRef = useRef(null);
    useEffect(() => {
        async function loadResume() {
            try {
                const data = await getResume();
                if (data.success) {
                    setUploadedFile(data.resume.filename);
                }
            } catch (err) {
                setUploadedFile("");
            }
        }
        loadResume();
    }, []);

    async function handleUpload() {
        if (!file) {
            alert("Please choose a resume first.");
            return;
        }

        try {
            setUploading(true);
            const data = await uploadResume(file);
            setUploadedFile(data.resume.filename);
            setFile(null);
            if (fileInputRef.current) {
                fileInputRef.current.value = "";
            }
            alert("Resume Uploaded Successfully");
        } catch (err) {
            console.error(err);
            alert("Upload Failed");
        } finally {
            setUploading(false);
        }
    }

    return (
        <div className="mx-auto max-w-3xl space-y-8">
            <div>
                <h1 className="text-4xl font-bold">
                    Resume
                </h1>
                <p className="mt-2 text-zinc-400">
                    Upload or replace your resume for AI-powered job matching.
                </p>
            </div>
            <div className="rounded-2xl border border-zinc-800 bg-zinc-900 p-8">
                <div className="flex items-center gap-4">
                    <FileText
                        className="text-blue-500"
                        size={34}
                    />
                    <div>
                        <h2 className="text-xl font-semibold">
                            Current Resume
                        </h2>
                        <p className="text-zinc-400">
                            {uploadedFile || "No resume uploaded"}
                        </p>
                    </div>
                </div>
                {uploadedFile && (
                    <div className="mt-5 flex items-center gap-2 text-green-400">
                        <CheckCircle size={18} />
                        Resume ready for AI matching
                    </div>
                )}
                <div className="mt-8 space-y-4">
                    <input
                        ref={fileInputRef}
                        type="file"
                        accept=".pdf"
                        className="hidden"
                        onChange={(e) => {
                            if (e.target.files?.length) {
                                setFile(e.target.files[0]);
                            }
                        }}
                    />
                    <button
                        type="button"
                        onClick={() => fileInputRef.current?.click()}
                        className="rounded-lg border border-zinc-700 px-5 py-2 hover:bg-zinc-800"
                    >
                        {uploadedFile
                            ? "Choose New Resume"
                            : "Choose Resume"}
                    </button>
                    <p className="text-zinc-400">
                        {file
                            ? file.name
                            : "No file selected"}
                    </p>
                </div>
                <button
                    onClick={handleUpload}
                    disabled={uploading}
                    className="mt-6 flex items-center gap-2 rounded-lg bg-blue-600 px-6 py-3 hover:bg-blue-700 disabled:opacity-50"
                >
                    <Upload size={18} />
                    {uploading
                        ? "Uploading..."
                        : uploadedFile
                            ? "Replace Resume"
                            : "Upload Resume"}
                </button>
            </div>
        </div>
    );
}