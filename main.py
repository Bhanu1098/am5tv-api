from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.templating import Jinja2Templates

app = FastAPI(
    title="AM5TV Login API"
)

templates = Jinja2Templates(directory="templates")
class MobileRequest(BaseModel):
    mobile: str

# Request model for Verify OTP
class VerifyOTPRequest(BaseModel):
    mobile: str
    otp: str

@app.get("/")
def home():
    return {"message": "AM5TV API Running"}

@app.post("/send-otp")
def send_otp(data: MobileRequest):
    return {
        "message": "OTP sent successfully",
        "mobile": data.mobile
    }

@app.post("/verify-otp")
def verify_otp(data: VerifyOTPRequest):

    if data.otp == "1234":
        return {
            "message": "Login Successful"
        }

    return {
        "message": "Invalid OTP"
    }

    
    
@app.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )
    