import { useState } from "react";
import api from "../services/api";

export default function Dashboard() {
  const [files, setFiles] = useState([]);

  const handleUpload = async () => {
    if (files.length === 0) {
      alert("Select PDFs first");
      return;
    }

    const formData = new FormData();

    for (let i = 0; i < files.length; i++) {
      formData.append("files", files[i]);
    }

    try {
      const res = await api.post("/documents/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      alert("Merged successfully!");
      console.log(res.data);
    } catch (err) {
      alert("Upload failed");
    }
  };

  return (
    <div style={{ padding: "40px" }}>
      <h2>Upload & Merge PDFs</h2>

      <input
        type="file"
        multiple
        accept="application/pdf"
        onChange={(e) => setFiles(e.target.files)}
      />

      <br /><br />

      <button onClick={handleUpload}>
        Upload & Merge
      </button>
    </div>
  );
}