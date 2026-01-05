from typing import Optional
from app.config import settings
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(to_email: str, subject: str, html_content: str) -> bool:
    """Send email using SMTP"""
    if not settings.SMTP_HOST or not settings.SMTP_USER or not settings.SMTP_PASSWORD:
        # If email not configured, just log (for development)
        print(f"Email not configured. Would send to {to_email}: {subject}")
        return True
    
    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = settings.EMAIL_FROM
        msg['To'] = to_email
        
        msg.attach(MIMEText(html_content, 'html'))
        
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.send_message(msg)
        
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def send_verification_email(to_email: str, verification_token: str) -> bool:
    """Send email verification email"""
    verification_url = f"{settings.FRONTEND_URL}/verify-email?token={verification_token}"
    html_content = f"""
    <html>
      <body>
        <h2>Verify Your Email</h2>
        <p>Please click the link below to verify your email address:</p>
        <p><a href="{verification_url}">Verify Email</a></p>
        <p>If you didn't create an account, please ignore this email.</p>
      </body>
    </html>
    """
    return send_email(to_email, "Verify Your Email - PriceTracker", html_content)

def send_price_alert_email_content(
    product_title: str,
    product_url: str,
    old_price: str,
    new_price: str,
    price_change_percent: float
) -> str:
    """Generate HTML content for price alert email"""
    change_color = "green" if price_change_percent < 0 else "red"
    change_icon = "⬇️" if price_change_percent < 0 else "⬆️"
    
    return f"""
    <html>
      <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 30px; text-align: center; color: white;">
          <h1 style="margin: 0;">💰 Price Alert!</h1>
        </div>
        <div style="padding: 30px; background: #f9f9f9;">
          <h2 style="color: #333;">{product_title}</h2>
          <div style="background: white; padding: 20px; border-radius: 8px; margin: 20px 0;">
            <p style="font-size: 18px; margin: 10px 0;">
              <strong>Old Price:</strong> <span style="text-decoration: line-through; color: #999;">{old_price}</span>
            </p>
            <p style="font-size: 24px; margin: 10px 0; color: {change_color};">
              <strong>New Price:</strong> {new_price} {change_icon}
            </p>
            <p style="font-size: 16px; color: {change_color};">
              <strong>Change:</strong> {abs(price_change_percent):.2f}%
            </p>
          </div>
          <a href="{product_url}" 
             style="display: inline-block; background: #667eea; color: white; padding: 15px 30px; 
                    text-decoration: none; border-radius: 5px; font-weight: bold; margin-top: 20px;">
            View Product →
          </a>
        </div>
        <div style="text-align: center; padding: 20px; color: #999; font-size: 12px;">
          <p>You're receiving this because you're tracking this product on PriceTracker.</p>
        </div>
      </body>
    </html>
    """


