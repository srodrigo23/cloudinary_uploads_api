import os
import logging
import cloudinary
import cloudinary.uploader
from dotenv import load_dotenv

load_dotenv()
          
class CloudinaryConfig:
    def __init__(self):
        self.cloud_name = os.getenv('CLOUD_NAME')
        self.api_key = os.getenv('CLOUD_API_KEY')
        self.api_secret = os.getenv('CLOUD_API_SECRET')

        if not all([self.cloud_name, self.api_key, self.api_secret]):
            logging.error("Cloudinary configuration environment variables are not set properly.")
            raise EnvironmentError("Cloudinary configuration environment variables are missing.")
        
    def configure_cloudinary(self):
        try:
            cloudinary.config(
                cloud_name=self.cloud_name,
                api_key=self.api_key,
                api_secret=self.api_secret
            )
            logging.info("Cloudinary configured successfully.")
        except Exception as e:
            logging.error(f"Failed to configure Cloudinary: {e}")
            raise RuntimeError(f"Error configuring Cloudinary: {e}")
    
    def upload_image(self, image_path, public_id, folder):
        self.configure_cloudinary()
        try:
            #logging.info(f"Uploading image to Cloudinary: {image_path}, folder: {folder}, public_id: {public_id}")
            result = cloudinary.uploader.upload(image_path, folder=folder, public_id=public_id)
            #logging.info("Image uploaded successfully.")
            return result
        except Exception as e:
            logging.error(f"Error uploading image to Cloudinary: {e}")
            raise RuntimeError(f"Error uploading image to Cloudinary: {e}")
