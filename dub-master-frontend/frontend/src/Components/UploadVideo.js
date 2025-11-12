import React, { useState } from "react";
import UploadBackground from "../Assets/about-background.png";
import UploadBackgroundImage from "../Assets/about-background-image.png";
import { FaUpload } from "react-icons/fa";
import { ImSpinner2 } from "react-icons/im";
import Navbar from "./Navbar";
import Footer from "./Footer";
import "./UploadVideo.css";
import axios from "axios";

const UploadVideo = () => {
  const [isUploading, setIsUploading] = useState(false);
  const [file, setFile] = useState(null);
  const [responseData, setResponseData] = useState(null);
  const [errorMessage, setErrorMessage] = useState("");

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) return alert("Please select a file to upload.");

    const formData = new FormData();
    formData.append("file", file);

    setIsUploading(true);
    setErrorMessage("");
    setResponseData(null);

    try {
      const response = await axios.post(
        "http://127.0.0.1:7171/api/upload-video/",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
          timeout: 0, // ⏱️ Wait indefinitely
        }
      );

      const data = response.data;
      if (data.succeeded || data.Succeeded) {
        console.log(data);
        setResponseData(data.data);
      } else {
        setErrorMessage(data.message || "Upload failed.");
      }
    } catch (err) {
      setErrorMessage(err.response?.data?.message || "Upload failed.");
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <>
      <Navbar />
      <div className="upload-section-container">
        <div className="upload-background-image-container">
          <img src={UploadBackground} alt="" />
        </div>
        <div className="upload-section-image-container">
          <img src={UploadBackgroundImage} alt="" />
        </div>
        <div className="upload-section-text-container">
          <h1 className="upload-primary-heading">
            Upload Your Video for Dubbing
          </h1>

          <div className="upload-file-upload-card">
            <div className="upload-file-upload-box">
              <FaUpload size={50} />
              <p>Upload your video file</p>
              <input
                type="file"
                accept="video/mp4"
                onChange={handleFileChange}
              />
            </div>

            <button
              className="upload-upload-button"
              onClick={handleUpload}
              disabled={isUploading}
            >
              {isUploading ? (
                <>
                  <ImSpinner2 className="spinner" size={20} />
                  &nbsp;Processing...
                </>
              ) : (
                "Upload Video"
              )}
            </button>

            {isUploading && (
              <p style={{ marginTop: "1rem", color: "#333" }}>
                Please wait... processing might take several minutes.
              </p>
            )}

            {errorMessage && (
              <p
                className="error-message"
                style={{ color: "red", marginTop: "1rem" }}
              >
                {errorMessage}
              </p>
            )}
          </div>

          {responseData && (
            <div className="video-results-container">
              <h2>Dubbed Results</h2>
              <div className="videos-display">
                <div>
                  <h3>Original Video</h3>
                  <video controls width="300" src={URL.createObjectURL(file)} />
                </div>
                <div>
                  <h3>Dubbed Video</h3>
                  <video controls width="300" src={responseData.file_path} />
                </div>
              </div>
              <div className="video-texts">
                <h3>English Transcription</h3>
                <p>{responseData.english_text}</p>
                <h3>Hindi Translation</h3>
                <p>{responseData.hindi_text}</p>
              </div>
            </div>
          )}
        </div>
      </div>
      <Footer />
    </>
  );
};

export default UploadVideo;
