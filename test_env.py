from dotenv import load_dotenv
import os

load_dotenv()
print(os.getenv("GOOGLE_OAUTH_CLIENT_ID"))
