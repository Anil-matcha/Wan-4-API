import os

from wan_api import WanAPI

api = WanAPI()
job = api.reference_to_video("The person from the reference image walks through a rainy street.",
                             images_list=[os.environ["MUAPI_REFERENCE_IMAGE_URL"]])
print(api.wait_for_completion(job["request_id"]))
