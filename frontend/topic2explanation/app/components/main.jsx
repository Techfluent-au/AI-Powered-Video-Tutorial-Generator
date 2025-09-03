"use client";
import React from "react";
import { useState, useEffect, useCallback } from "react";
import Box1 from "./box1";
import Box2 from "./box2";
import { generateOutput } from "./generateoutput";

const API_BASE_URL = "http://127.0.0.1:8000";

export default function Main() {
  // Input states
  const [message, setMessage] = useState("");
  const [level, setLevel] = useState("beginner");
  const [age, setAge] = useState(18);
  const [creative, setCreative] = useState(8);
  const [humour, setHumour] = useState(6);
  const [characterName, setCharacterName] = useState("Benjamin");

  // Job status states
  const [jobId, setJobId] = useState(null);
  const [jobStatus, setJobStatus] = useState("idle"); // idle, pending, success, failed
  const [statusMessage, setStatusMessage] = useState("");
  const [videoUrl, setVideoUrl] = useState("");

  const startJob = async () => {
    setJobStatus("pending");
    setVideoUrl("");
    setStatusMessage("Starting video generation job...");
    const newJobId = await generateOutput(
      message,
      level,
      age,
      creative,
      humour,
      characterName
    );

    if (newJobId) {
      setJobId(newJobId);
      setStatusMessage("Job started! Polling for status...");
    } else {
      setJobStatus("failed");
      setStatusMessage("Failed to start job.");
    }
  };

  const checkJobStatus = useCallback(async () => {
    if (!jobId || jobStatus !== "pending") {
      return;
    }

    const response = await fetch(`${API_BASE_URL}/task_status/${jobId}`);
    if (!response.ok) {
        setStatusMessage("Error fetching job status.");
        return;
    }

    const data = await response.json();
    setStatusMessage(`Checking status... Current state: ${data.status}`);

    if (data.status === "SUCCESS") {
      setJobStatus("success");
      const videoPath = data.result;
      setVideoUrl(`${API_BASE_URL}/${videoPath}`);
      setJobId(null); // Stop polling
      setStatusMessage("Video generated successfully!");
    } else if (data.status === "FAILURE") {
      setJobStatus("failed");
      setStatusMessage(`Job failed: ${data.error}`);
      setJobId(null); // Stop polling
    }
    // If status is PENDING or STARTED, do nothing and wait for the next poll.
  }, [jobId, jobStatus]);


  useEffect(() => {
    if (jobId && jobStatus === "pending") {
      const intervalId = setInterval(() => {
        checkJobStatus();
      }, 5000); // Poll every 5 seconds

      return () => clearInterval(intervalId); // Cleanup on component unmount or when jobId/status changes
    }
  }, [jobId, jobStatus, checkJobStatus]);


  return (
    <div className="flex-grow grid grid-cols-4 mx-4 my-6 space-x-4">
      <div className="glass col-span-3">
        <Box1
          message={message}
          setMessage={setMessage}
          startJob={startJob}
          jobStatus={jobStatus}
          statusMessage={statusMessage}
          videoUrl={videoUrl}
        />
      </div>
      <div className="glass col-span-1">
        <Box2
          level={level}
          setLevel={setLevel}
          age={age}
          setAge={setAge}
          creative={creative}
          setCreative={setCreative}
          humour={humour}
          setHumour={setHumour}
          characterName={characterName}
          setCharacterName={setCharacterName}
        />
      </div>
    </div>
  );
}
