import { apiRequest } from "./client";

export async function analyzeEmotion(imageBlob) {
  const formData = new FormData();
  formData.append("image", imageBlob, "snapshot.jpg");

  return apiRequest("/emotion/analyze", {
    method: "POST",
    body: formData, 
  });
}
