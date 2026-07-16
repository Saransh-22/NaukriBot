import api from "./api";
export async function uploadResume(file) {
    const form = new FormData();
    form.append("file", file);
    const res = await api.post(
        "/resume/upload",
        form,
        {
            headers: {
                "Content-Type": "multipart/form-data",
            },
        }
    );
    return res.data;
}
export async function getResume() {
    const res = await api.get("/resume");
    return res.data;
}