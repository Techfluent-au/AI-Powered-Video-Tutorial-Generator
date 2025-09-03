export const generateOutput = async (
  message,
  level,
  age,
  creative,
  humour,
  characterName
) => {
  const headers = new Headers();
  headers.append("Content-Type", "application/json");
  const username = process.env.NEXT_PUBLIC_BASIC_AUTH_USERNAME;
  const password = process.env.NEXT_PUBLIC_BASIC_AUTH_PASSWORD;
  headers.append("Authorization", "Basic " + btoa(`${username}:${password}`));

  const body = JSON.stringify({
    message,
    level,
    age,
    creative,
    humour,
    characterName,
  });

  const apiUrl =
    process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000/videoCreate";

  const response = await fetch(apiUrl, {
    method: "POST",
    body: body,
    headers: headers,
  });

  if (response.ok) {
    const data = await response.json();
    return data.task_id;
  } else {
    console.error("Error starting task:", response.statusText);
    return null;
  }
};
