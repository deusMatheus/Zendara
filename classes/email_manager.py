from classes.db_manager import db_manager as db
from email.message import EmailMessage
import email.mime.application
import mimetypes

import ssl
import smtplib

class email_manager:

    def __init__(self):
        self.email = 'matheus.deusrpg@gmail.com'
        self.password = 'oakglwpmqjifxgse'

    def send_email(self, to_email, subject, body, file_path):
        message = EmailMessage()
        message['From'] = self.email
        message['To'] = to_email
        message['Subject'] = subject
        message.set_content('hehe')
#        filename = 'db.db'
#        fp = open(file_path,'rb')
#        message.add_attachment(file_path)
#        message.attach(mime)
##        att = email.mime.application.MIMEApplication(fp.read(),_subtype="db")
#        fp.close()
#        att.add_header('Content-Disposition','attachment',filename=filename)
#        message.attach(att)

#        with open(file_path,'rb') as content_file:
#            content = content_file.read()
#            message.add_attachment(content,maintype = 'application',subtype = 'db', filename = 'db.db')

        safe = ssl.create_default_context()

        with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=safe) as smtp:
            smtp.login(self.email, self.password)
            smtp.sendmail(
                self.email,
                to_email,
                message.as_string()
            )