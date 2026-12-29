import { useEffect, useState } from "react";
import { apiGet } from "./api.js";

export default function SystemStatus() {
  const [status, setStatus] = useState("Checking connection…");

  useEffect(() => {
    apiGet("/health/db")
      .then(() => setStatus("Server and database connected"))
      .catch(() => setStatus("Server or database unavailable"));
  }, []);

  return <p role="status">{status}</p>;
}
