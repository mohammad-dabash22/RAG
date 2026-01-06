from .BaseController import BaseController
from .ProjectController import ProjectController
from fastapi import UploadFile
from models import ResponseSignal
import random
import string
import re
import os

class DataController(BaseController):
    
    def __init__(self):
        super().__init__()
        self.size_scale = 1024 * 1024 # convert MB to bytes


    def validate_uploaded_file(self, file: UploadFile):

        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value

        if file.size > self.app_settings.FILE_MAX_SIZE * self.size_scale:
            return False, ResponseSignal.FILE_SIZE_EXCEEDS_MAX_SIZE.value
        return True, ResponseSignal.FILE_VALIDATION_SUCCESS.value


    def generate_unique_filepath(self, orig_filename: str, project_id: str):

        random_key = ProjectController().generate_random_string(length=12) 
        project_path = ProjectController().get_project_path(project_id=project_id)

        cleaned_filename = self.get_clean_filename(
            orig_filename=orig_filename
        )

        new_file_path = os.path.join(
            project_path,
            random_key + "_" + cleaned_filename
        )
        
        while os.path.exists(new_file_path):
            random_key = self.generate_random_string(length=12)
            new_file_path = os.path.join(
                project_path,
                random_key + "_" + cleaned_filename
            ) 

        return new_file_path, random_key + "_" + cleaned_filename
    
    def get_clean_filename(self, orig_filename: str):
        
        # remove any special characters, except underscore and .
        cleaned_filename = re.sub(r'[^\w.]', '', orig_filename.strip())

        # replace spaces with underscores
        cleaned_filename = cleaned_filename.replace(" ", "_")

        return cleaned_filename