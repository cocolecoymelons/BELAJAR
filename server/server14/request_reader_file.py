import time
from errors import BadRequest

def read_request(connectServer):

  data = b""
  deadline=time.time() + 15
  
  while b"\r\n\r\n" not in data:

    remaining_time = deadline - time.time()
    
    if remaining_time <= 0:
      raise TimeoutError
    connectServer.settimeout(remaining_time)
    
    chunk = connectServer.recv(4096)
    
    if not chunk:
  
      return None, b""
  
    data += chunk

    if len(data) > 16_384:
      raise BadRequest("Header is too large.")

  header_part, _, body = data.partition(b'\r\n\r\n')

  try:
    
    header_text = header_part.decode()

  except UnicodeDecodeError:

    raise BadRequest("Header is not valid text.")

  content_length = 0
  for line in header_text.split("\r\n")[1:]:

    first_line, _, value = line.partition(":")

    if first_line.lower() == "content-length":

      try:
        
        content_length = int(value.strip())

      except ValueError:
        
        raise BadRequest("Content length is not a number.")

  if content_length < 0 or content_length > 10_000:

    raise BadRequest("Body is too large or not providing the requirements.")

  while len(body) < content_length:

    remaining_time = deadline - time.time()

    if remaining_time <= 0:
      raise TimeoutError
    connectServer.settimeout(remaining_time)
    
    chunk = connectServer.recv(4096)

    if not chunk:

      break

    body += chunk

  if len(body) < content_length:

    raise BadRequest("Body is incomplete.")

  return header_text, body[:content_length]