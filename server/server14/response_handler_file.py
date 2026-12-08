import socket, time, html, re, traceback, ssl, secrets
from urllib.parse import parse_qs, urlsplit

from server_sql_code import login_validation, sign_up
from cookie_reader_file import read_cookie
from request_reader_file import read_request
from make_response import make_response
from errors import BadRequest

cookie_sessions = {}

routes = {
  "/": ["GET"],
  "/login": ["GET", "POST"],
  "/profile": ["GET"],
  "/logout": ["POST"],
  "/sign-up":["POST"],
  "/sign-up-process": ["POST"]
}

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="../cert.pem", keyfile="../key.pem")

def safe_send(connectServer, data):

    try:
      connectServer.settimeout(5)
      connectServer.sendall(data)
    except OSError as e:
      print("Failed to send response", e)

def login_page(error=""):
  
  error_html = f"<p style='color:red'>{html.escape(error)}</p>" if error else ""

  return(
    "<h1>Login</h1>"
    f"{error_html}"
    "<form method='POST' action='/login'>"
    "<input name='username' placeholder='Username'>"
    "<input id='pw' name='password' type='password' placeholder='Password'>"
    "<button type='button' onclick=\"let p=document.getElementById('pw'); p.type = p.type==='password' ? 'text' : 'password';\">👁️</button>"
    "<br>"
    "<button>Login</button>"
    "<button formaction='/sign-up'>Sign Up</button>"
    "</form>"
  )

def sign_up_page(error="", username=""):

  error_html = f"<p style='color:red'>{html.escape(error)}</p>" if error else ""
  
  return (
    "<h1>Sign-Up</h1>"
    f"{error_html}"
    "<form method='POST' action='/sign-up-process'>"
    f"<input name='username' placeholder='Username' value='{html.escape(username)}' required>"
    "<input id='pw' name='password' type='password' placeholder='Password' required>"
    "<button type='button' onclick=\"let p=document.getElementById('pw'); p.type = p.type==='password' ? 'text' : 'password';\">👁️</button>"
    "<br>"
    "<button type='submit'>Sign Up</button>"
    "</form>"
  )
  
  
def handle_requests(connectServer, serverAddress):

  connectServer.settimeout(15)

  try:

    connectServer = context.wrap_socket(connectServer, server_side=True)

  except (ssl.SSLError, OSError) as e:

    print("TLS Handshake failed.", e)
    traceback.print_exc()
    connectServer.close()
    return

  try:

    headerPart, request_body = read_request(connectServer)
    connectServer.settimeout(5)

    if headerPart is None:

      print("Empty Request.")

      return

    first_line = headerPart.split("\r\n")[0]

    try:
      
      method, path, version = first_line.split(" ")

    except ValueError:
      
      raise BadRequest

    url_parts = urlsplit(path)
    
    request_query = parse_qs(url_parts.query)
    path = url_parts.path

    if path in routes and method not in routes[path]:

      response = make_response("405 Method Not Allowed", "<h1>405 Method Not Allowed</h1>")

      
    elif path == "/":

      response = make_response("303 See Other","", location="/login")
      

    elif path == "/login" and method == "GET":
      
      response = make_response("200 OK", login_page())
      

    elif path == "/profile" and method == "GET":

      cookie_result = read_cookie(headerPart, "sess_id")
      username = cookie_sessions.get(cookie_result)

      if username is None:

        safe_send(connectServer, make_response("303 See Other", "<h1>You are not logged in. Please log in to continue.</h1>", location="/login"))

        return

      page = (

        f"<h1>Welcome back, {html.escape(username)}.</h1>"
        "<form method='POST' action='/logout'>"
        "<button>Logout</button>"
        "</form>"
      )
      
      response = make_response("200 OK", page)
      
    
    elif path == "/login" and method == "POST":
      
      try:
        form_data = parse_qs(request_body.decode())
      except UnicodeDecodeError:
        raise BadRequest("Body is not valid text.")
      
      username = form_data.get('username', [""])[0]
      password = form_data.get('password', [""])[0]

      if not re.fullmatch("[a-zA-Z0-9_]{1,25}", username):

        response = make_response("400 Bad Request", login_page("Username must not contain space and special characters with maximum length of 25 characters."))

      else:

        if login_validation(username,password):
          
        
          sess_id = secrets.token_urlsafe(32)
          cookie_sessions[sess_id] = username
          
          response = make_response("303 See Other", "", f"sess_id={sess_id}", "/profile")

        else:

          response = make_response("400 Bad Request", login_page("Wrong password or invalid username."))

 
    elif path == "/sign-up" and method == "POST":
      
      response = make_response("200 OK", sign_up_page())

      
    elif path == "/sign-up-process" and method == "POST":

      try:
        form_data = parse_qs(request_body.decode())
      except UnicodeDecodeError:
        raise BadRequest("Body is not a valid text.")

      username = form_data.get("username", [""])[0]
      password = form_data.get("password", [""])[0]

      if not re.fullmatch("[a-zA-Z0-9_]{1,25}", username):

        response = make_response("400 Bad Request", sign_up_page("Username must not contain space and special characters with maximum length of 25 characters.", username))

      elif not re.fullmatch("[\x20-\x7E]{8,72}", password):

        response = make_response("400 Bad Request", sign_up_page("Password must be 8-72 characters, using only letters, symbols and spaces.  .", username))    
        
      elif not sign_up(username, password):

        response = make_response("409 Conflict", sign_up_page("Username is already used by someone else. Try another."))

      else:

        response = make_response("303 See Other", "", location="/login")
      
    
    elif path == "/logout" and method == 'POST':

      sess_id = read_cookie(headerPart, "sess_id")
      cookie_sessions.pop(sess_id, None)
      
      response = make_response("303 See Other", "", "sess_id=; Max-Age=0", "/login")
       
    else:

      response = make_response("404 Not Found", "<h1>404 Not Found</h1><p>Your request is not found.</p>")

    safe_send(connectServer, response)
  
  except BadRequest as e:
    traceback.print_exc()
    print(e)
    safe_send(connectServer, make_response("400 Bad Request", "<h1>400 Bad Request</h1><p>Invalid request.</p>"))

  except TimeoutError as e:
    traceback.print_exc()
    print(e)
    safe_send(connectServer, make_response("408 Request Timeout", "<h1>408 Request Timeout</h1><p>Request Timeout, please try again.</p>"))

  except Exception as e:

    traceback.print_exc()
    print(e)
    safe_send(connectServer, make_response("500 Internal Server Error", "<h1>500 Internal Server Error</h1><p>Something went wrong on our end. Please try again in a few moments.</p>"))
    
  finally:

    connectServer.close()