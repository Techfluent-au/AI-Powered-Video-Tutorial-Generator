from datetime import datetime
import os
from celery_config import celery_app
from functions.create_audio_image_function import create_audio_image
from functions.create_script_function import create_script
from functions.create_video_from_audio_function import create_video_from_audio
from functions.create_image_videos_function import create_image_videos
from functions.combine_videos_function import combine_videos

@celery_app.task(bind=True)
def generate_video_task(self, topic_name, level_of_explanation, age, creativity_level, humour_level, character_name):
    """
    Celery task to generate a video.
    """
    timestamp_val = datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
    # Redefine timestamp to be a path prefix inside the 'jobs' directory
    timestamp = f"jobs/{timestamp_val}"

    os.makedirs(timestamp, exist_ok=True)
    os.makedirs(f'{timestamp}/audio', exist_ok=True)
    os.makedirs(f'{timestamp}/images', exist_ok=True)
    os.makedirs(f'{timestamp}/video', exist_ok=True)
    os.makedirs(f'{timestamp}/video_temp', exist_ok=True)
    os.makedirs(f'{timestamp}/image_videos', exist_ok=True)

    try:
        script = create_script(topic_name, level_of_explanation,
                               age, creativity_level, humour_level)
        # The sub-functions will now use the new timestamp which includes the 'jobs' prefix
        create_audio_image(script, character_name, timestamp)
        create_video_from_audio(timestamp, character_name)
        create_image_videos(timestamp)
        combine_videos(timestamp)

        final_video_path = f"{timestamp}/final_video.mp4"
        return final_video_path
    except Exception as e:
        self.update_state(state='FAILURE', meta={'exc_type': type(e).__name__, 'exc_message': str(e)})
        raise
