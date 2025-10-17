from .models import Application
import hashlib


def authenticate(app_id, secret_key):
    try:
        application = Application.objects.get(app_id=app_id)
        if application.secret_key == secret_key:
            return True
        else:
            return False
    except Application.DoesNotExist:
        return False




def create_sha256_hash(input_string):
    """
    Creates a SHA-256 hash from a given string.
    
    Args:
        input_string (str): The string to hash
        
    Returns:
        str: The hexadecimal representation of the SHA-256 hash
    """
    # Encode the string to bytes (SHA-256 requires bytes)
    encoded_string = input_string.encode('utf-8')
    
    # Create SHA-256 hash
    hash_object = hashlib.sha256(encoded_string)
    
    # Return the hexadecimal representation
    return hash_object.hexdigest()


