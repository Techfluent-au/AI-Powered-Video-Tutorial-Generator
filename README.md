# AI-Generated Video Tutorials with Character Animation and Slides! 🎥🤖📝🎨

This AI tool helps you create captivating and informative AI-generated video tutorials on any topic! With a charming character featuring facial animation and informative slides, it can explain any topic with ease. The best part? You have full control over the tutorial's creativity, humor, level of explanation, character appearance, and voice. ❤️✨

Give it a try for free! 🔥 It leverages the powerful capabilities of various tools.

# 🚀 Features
- 🧠 The script is generated using Cohere's language model. (You can obtain a trial API key for free!)
- 🗣️ Seamless integration with Edge TTS for high-quality voiceovers.
- 😄 Engaging facial animation powered by SadTalker.
- 🖼️ Eye-catching and relevant images from Google for slides.
- 🎨 Customizable creativity, humor, explanation level, character appearance, and voice.

# ✨ Quick Demo


https://github.com/AkshitIreddy/AI-Powered-Video-Tutorial-Generator/assets/90443032/0a1fb05a-8290-4391-b329-96f04dcae7a1


# ✨ Full Demo


https://github.com/AkshitIreddy/AI-Powered-Video-Tutorial-Generator/assets/90443032/9eb78053-dd53-4fac-b0da-6139e21943e8


https://github.com/AkshitIreddy/AI-Powered-Video-Tutorial-Generator/assets/90443032/b933a178-e8c1-4660-8b60-74a8d29faa2e


# 🚨 Requirements
Open up a terminal and go to backend directory

For Windows
```sh
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
For Linux or Mac
```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Also install sadtalker(https://github.com/OpenTalker/SadTalker#%EF%B8%8F-1-installation), the sadtalker directory must be inside backend. Run the sadtalker webui once so that the venv environment is created.

### 🔑 Environment Variables
This project uses environment variables for configuration. You will need to create `.env` files for both the backend and frontend.

**Backend Setup**
1. Navigate to the `backend` directory.
2. Create a copy of `.env.example` and name it `.env`.
3. Open the `.env` file and add your Cohere API key.
```sh
# backend/.env

# Basic Authentication Credentials
BASIC_AUTH_USERNAME=myusername
BASIC_AUTH_PASSWORD=mypassword

# Cohere API Key
COHERE_API_KEY=your_cohere_api_key_here
```

**Frontend Setup**
1. Navigate to the `frontend/topic2explanation` directory.
2. Create a copy of `.env.local.example` and name it `.env.local`.
3. The default values in this file should work for local development.
```sh
# frontend/topic2explanation/.env.local

# The full URL to the backend's /videoCreate endpoint
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000/videoCreate

# Basic Authentication credentials for the backend
NEXT_PUBLIC_BASIC_AUTH_USERNAME=myusername
NEXT_PUBLIC_BASIC_AUTH_PASSWORD=mypassword
```

### ⚙️ Additional Requirements: Redis
This project now uses Celery for asynchronous task processing, which requires a message broker. The recommended broker is Redis.

- **Install Redis**: Follow the official instructions for your operating system at [redis.io/docs/getting-started/](https://redis.io/docs/getting-started/).
- **Run Redis**: Start the Redis server. By default, it runs on `localhost:6379`.

# 🔌 How to use
The application now consists of three main components that need to be running simultaneously: the Frontend, the Backend API (FastAPI), and the Backend Worker (Celery).

### 1. Run the Frontend
Open a terminal and navigate to the frontend directory:
```sh
cd frontend/topic2explanation
npm run dev
```
The frontend will be available at `http://localhost:3000`.

### 2. Run the Backend API
Open a second terminal and navigate to the backend directory. Make sure your Python virtual environment is activated.
```sh
cd backend
source .venv/bin/activate  # Or .venv\Scripts\activate on Windows
uvicorn main:app --reload
```
The API server will be available at `http://localhost:8000`.

### 3. Run the Backend Worker
Open a third terminal and navigate to the backend directory. Make sure your Python virtual environment is activated.
```sh
cd backend
source .venv/bin/activate  # Or .venv\Scripts\activate on Windows
celery -A tasks worker --loglevel=info
```
The Celery worker will connect to Redis and wait for video generation tasks from the API.


# 🎨 Customizability 
To change the character and voice, you need to put your desired character in characters directory. It must be in 640x720 resolution and for the voice you can choose a voice from the voice list which can be seen using this command.

```sh
edge-tts --list-voices
```

Once you find a voice you like add it in the create_audio_image function 
```sh
character_dict = {'Benjamin': "en-GB-RyanNeural",
                  'Sophia': 'en-IE-EmilyNeural'}
``` 

# 📝 How it works
✨ It all starts with the creation of a script using the create_script function. 📜 This function takes various parameters such as topic, level of explanation, target audience age, creativity, and humor. 🎭 With these parameters in mind, the script is carefully crafted to explain the chosen topic. To accomplish this, we leverage the power of the Cohere API and Langchain. 🤝

🎙️ Once the script is ready, we move on to the create_audio_image function. This function splits the script into smaller sentences, which are then used to generate audio dialogues using Microsoft's Edge Text-to-Speech (TTS) service. 🗣️ In parallel, we generate a search query for each sentence using Cohere and Langchain once again. These search queries help us retrieve relevant images from Google, which will be used as slides in the presentation. 🖼️

🎥 With the audio files and character images in place, we proceed to create the videos using the Sadtalker library. 🎬 First, we generate videos for the character animations, and then we transform the still images from Google into slide videos. 🎞️ These slide videos will be seamlessly integrated into the final video presentation. To add an element of randomness, we assign a random number to each video and slide pair. Based on this number, we position the slides and talking character either to the left or right, or even use the image as the background. The talking character may appear in the bottom left or right corner of the screen. 🎯

📼 Finally, we save the completed video, combining the slide videos and character animation videos. The resulting video is now ready to be shared! 🎉 To bring it all together, we rely on FastAPI for the backend, and for the frontend, we utilize Next.js and Tailwind CSS. 🚀

# ❤️ Thanks
If you found this interesting check out Alystria AI for more fun projects
```sh
https://www.linkedin.com/company/alystria-ai
```

- 🌐 Github: https://github.com/AkshitIreddy
- 💡 LinkedIn: https://www.linkedin.com/in/akshit-ireddy
- ✍️ Medium: https://medium.com/@akshit.r.ireddy
- 🐤 Twitter: https://twitter.com/akshit_ireddy

