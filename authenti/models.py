from django.db import models
import hashlib

class Application(models.Model):
    app_id = models.CharField(max_length=255)
    app_name = models.CharField(max_length=255)
    secret_key = models.CharField(max_length=1000)  # fixed spelling

    def __str__(self):
        return self.app_name

    def encode_secret_key(self, input_string):
        encoded_string = input_string.encode('utf-8')
        hash_object = hashlib.sha256(encoded_string)
        return hash_object.hexdigest()

    def save(self, *args, **kwargs):
        # Hash the secret_key only if it's not already hashed (e.g., not a 64-char SHA-256 hex digest)
        if self.secret_key and len(self.secret_key) != 64:
            self.secret_key = self.encode_secret_key(self.secret_key)
        elif not self.secret_key:
            self.secret_key = self.encode_secret_key(self.app_id)
        super().save(*args, **kwargs)
