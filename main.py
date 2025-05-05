import socket
import psutil  # interface için gerekli olan kütüphane
from binascii import hexlify  # convert etme işlemi için 
import subprocess
import time
import sys
import struct  # SNTP için binary veriyi çözmek için
import random  # Rastgele ID için

# Socket ayarları için varsayılan değerler
TIMEOUT = 10  # saniye
BUFFER_SIZE = 2048  # byte
LOG_FILE = "network_diagnostic_log.txt"  # log dosyası adı

# SNTP zamanını global olarak almak için
def get_sntp_time():
    NTP_SERVER = "pool.ntp.org"
    NTP_PORT = 123
    TIME1970 = 2208988800
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        client.settimeout(TIMEOUT)
        request = b'\x1b' + 47 * b'\0'
        client.sendto(request, (NTP_SERVER, NTP_PORT))
        response, _ = client.recvfrom(BUFFER_SIZE)
        ntp_time = struct.unpack("!12I", response)[10]
        ntp_time -= TIME1970
        client.close()
        return ntp_time
    except (socket.error, struct.error):  # Spesifik hataları yakala
        return time.time()  # Hata olursa yerel zamanı kullan

def log_message(message):
    """Log mesajını dosyaya ve ekrana yazar"""
    try:
        timestamp = time.ctime(get_sntp_time())
        log_entry = f"[{timestamp}] {message}"
        print(log_entry)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(log_entry + "\n")
    except OSError as e:
        print(f"Log Error: Could not write timestamp - {e}")
        print(message)  # Hata olsa bile mesajı ekrana yaz

def local_machine_info():
    print("This Gives you the general information about the machine that u recentşy used.")
    try:
        hostName = socket.gethostname()
        ipAddr = socket.gethostbyname(hostName)
        log_message(f"Host Name: {hostName}")
        log_message(f"IP Address: {ipAddr}")
    except socket.gaierror as e:
        log_message(f"Error retrieving hostname or IP: {e}")
    except Exception as e:  
        log_message(f"Unexpected error: {e}")

def get_network_interfaces():
    """Makinedeki tüm ağ interfacelerinin ve iplerin listesi:"""
    print("This func provides a list of network interfaces and their IP address on this machine.")
    try:
        interfaces = psutil.net_if_addrs()
        for interface, addresses in interfaces.items():
            log_message(f"Interface: {interface}")
            for addr in addresses:
                if addr.family == socket.AF_INET:  # IPv4 adreslerini al
                    log_message(f"Interface: {interface}, IP: {addr.address}")
                elif addr.family == socket.AF_INET6: 
                    log_message(f"IP v6: {addr.address}")
                elif addr.family == socket.AF_LINK:
                    log_message(f"MAC: {addr.address}")
    except Exception as e:
        log_message(f"An error occured: {e}")

def echo_test_Server(host='localhost', port=12345):  # echo demek clienttan gelen veriyi alma ve aynen geri iletme 
    print("You will see how the echo works as a Server.")
    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # soket oluşturur.
        server_socket.settimeout(TIMEOUT)  # Zaman aşımı ayarı
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, BUFFER_SIZE)  # Alım buffer boyutu
        server_socket.bind((host, port))  # ip ve portu bağladık yani bu ipye bu porttan ulaş
        server_socket.listen(1)  # portu dinlemeye aldık 
        
        log_message(f"Listening with timeout={TIMEOUT}s, buffer={BUFFER_SIZE} bytes")
        conn, client_address = server_socket.accept()  # bağlanıtyı almak için
        log_message(f"Connection established with {client_address}")  # client adresini görmek için 

        data = conn.recv(BUFFER_SIZE)  # 1024 byte buffer yaptık. 
        if data:  # data geldiyse onu decode et
            log_message(f"Received: {data.decode()}")
            conn.send(data)  # echo işte bu
            log_message("Echo sent back to client")
        else:
            log_message("No data received within timeout")

        server_socket.close()  # boşa açık durmasın 
        conn.close()
        log_message("Server closed")
        """Burada öncelikle bir ip ve port belirledik ve bunları dinlemeye adlık
        dinleme bittiğiinde yani bir bağlantı gerçekleştiğinde görecez
        ps. burası server tarafı çünkü dinlemeye alıyoruz"""
    except socket.timeout:
        log_message(f"Error: Connection timed out after {TIMEOUT} seconds")
    except Exception as e: 
        log_message(f"Error: {e}")

def echo_Client(host="localhost", port=12345):
    """echo servera veri gönderecez ve geri alacaz """
    print("This one provides the Client side of Echo Message passing")
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.settimeout(TIMEOUT)  # Zaman aşımı ayarı
        client_socket.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, BUFFER_SIZE)  # Gönderme buffer boyutu
        client_socket.connect((host, port))
        
        message = "Test Message"
        client_socket.send(message.encode())
        log_message(f"Sent message: {message}")

        response = client_socket.recv(BUFFER_SIZE).decode()
        log_message(f"Received message: {response}")

        if message == response:
            log_message("Success: Sent and received data match")
        else: 
            log_message("Fail: Sent and received data do not match")
    except socket.timeout:
        log_message(f"Error: Server response timed out after {TIMEOUT} seconds")
    except ConnectionRefusedError:
        log_message("Error: Could not connect to server, is it running?")
    except Exception as e:
        log_message(f"Error: {e}")
    finally:
        client_socket.close()

def ipv4_Converter():
    try:
        ip_addr = input("Present your ip to be converted:")
        packed_ip_addr = socket.inet_aton(ip_addr)
        unpacked_ip_addr = socket.inet_ntoa(packed_ip_addr)
        log_message(f"IP address: {ip_addr}")
        log_message(f"Packed (bytes): {packed_ip_addr} (hex: {packed_ip_addr.hex()})")
        log_message(f"Unpacked: {unpacked_ip_addr}")
        if ip_addr == unpacked_ip_addr:
            log_message("Conversion is successful!!")
    except Exception as e:
        log_message(f"Error occurred: {e}")

def run_echo_test_subprocess():
    host = "localhost"
    port = 12345
    subprocess.Popen(['start', 'cmd', '/k', r'C:\Users\furka\AppData\Local\Programs\Python\Python310\python.exe', r'C:\Users\furka\OneDrive\Belgeler\3.Sınıf\Network Programming\Project\main.py', '--server'], 
                     shell=True)
    log_message("Waiting for server to start...")
    time.sleep(5)
    echo_Client(host, port)
    log_message("Echo Test completed (close the server terminal manually).")

def sntp_time_sync():
    print("This will sync your time with an SNTP server or show the difference.")
    NTP_SERVER = "pool.ntp.org"
    NTP_PORT = 123
    TIME1970 = 2208988800

    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        client.settimeout(TIMEOUT)  # Zaman aşımı ayarı
        request = b'\x1b' + 47 * b'\0'
        client.sendto(request, (NTP_SERVER, NTP_PORT))
        response, _ = client.recvfrom(BUFFER_SIZE)
        ntp_time = struct.unpack("!12I", response)[10]
        ntp_time -= TIME1970
        server_time = time.ctime(ntp_time)
        local_time = time.time()
        local_time_str = time.ctime(local_time)
        time_diff = ntp_time - local_time

        log_message(f"Server Time (from {NTP_SERVER}): {server_time}")
        log_message(f"Local Time: {local_time_str}")
        log_message(f"Time Difference (Server - Local): {time_diff:.2f} seconds")
        if abs(time_diff) < 1:
            log_message("Your clock is almost in sync!")
        else:
            log_message("Your clock differs from the server. Consider syncing manually.")
        client.close()
    except socket.timeout:
        log_message(f"Error: SNTP server response timed out after {TIMEOUT} seconds")
    except socket.gaierror as e:
        log_message(f"Error connecting to NTP server: {e}")
    except Exception as e:
        log_message(f"Error occurred: {e}")

def simple_chat_server(host='localhost', port=12346):
    chat_id = random.randint(10000, 99999)
    log_file = f"chat_{chat_id}.txt"
    log_message(f"Running Simple Chat as Server (ID: {chat_id})...")
    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.settimeout(TIMEOUT)  # Zaman aşımı ayarı
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, BUFFER_SIZE)  # Alım buffer boyutu
        server_socket.bind((host, port))
        server_socket.listen(1)
        
        log_message(f"Waiting for a client to connect on {host}:{port} (timeout={TIMEOUT}s, buffer={BUFFER_SIZE} bytes)...")
        print("Type an empty message (just press Enter) or 'exit' to end the chat.")
        conn, client_address = server_socket.accept()
        log_message(f"Connection established with {client_address}")

        while True:
            data = conn.recv(BUFFER_SIZE).decode()
            if not data or data.lower() == "exit":
                log_message("Client disconnected or ended chat.")
                break
            log_message(f"Client: {data}")
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(f"Client [{time.ctime(get_sntp_time())}]: {data}\n")
            response = input("Your message: ")
            if response == "":
                log_message("Ending chat from server side.")
                conn.send("Server ended the chat.".encode())
                break
            conn.send(response.encode())
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(f"Server [{time.ctime(get_sntp_time())}]: {response}\n")
            log_message(f"Server sent: {response}")

        conn.close()
        server_socket.close()
        log_message(f"Chat server closed. Chat log saved to {log_file}")
    except socket.timeout:
        log_message(f"Error: No client connected within {TIMEOUT} seconds")
    except Exception as e:
        log_message(f"Error: {e}")

def simple_chat_client(host='localhost', port=12346):
    chat_id = random.randint(10000, 99999)
    log_file = f"chat_{chat_id}.txt"
    log_message(f"Running Simple Chat as Client (ID: {chat_id})...")
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.settimeout(TIMEOUT)  # Zaman aşımı ayarı
        client_socket.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, BUFFER_SIZE)  # Gönderme buffer boyutu
        client_socket.connect((host, port))
        log_message(f"Connected to server at {host}:{port} (timeout={TIMEOUT}s, buffer={BUFFER_SIZE} bytes)")
        print("Type an empty message (just press Enter) or 'exit' to end the chat.")

        while True:
            message = input("Your message: ")
            client_socket.send(message.encode())
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(f"Client [{time.ctime(get_sntp_time())}]: {message}\n")
            if message == "" or message.lower() == "exit":
                log_message("Chat ended.")
                break
            log_message(f"Client sent: {message}")
            response = client_socket.recv(BUFFER_SIZE).decode()
            log_message(f"Server: {response}")
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(f"Server [{time.ctime(get_sntp_time())}]: {response}\n")
            if response == "Server ended the chat.":
                log_message("Server ended the chat.")
                break

        client_socket.close()
        log_message(f"Chat ended. Chat log saved to {log_file}")
    except socket.timeout:
        log_message(f"Error: Server response timed out after {TIMEOUT} seconds")
    except ConnectionRefusedError:
        log_message("Error: Could not connect to server, is it running?")
    except Exception as e:
        log_message(f"Error: {e}")

def run_simple_chat():
    print("\nSimple Chat Module:")
    try:
        mode = input("Run as server (s) or client (c)? [s/c]: ").lower()
        host = "localhost"
        port = 12346
        if mode == 's':
            simple_chat_server(host, port)
        elif mode == 'c':
            simple_chat_client(host, port)
        else:
            log_message("Invalid choice! Please enter 's' or 'c'.")
    except ValueError:
        log_message("Please enter a valid choice!")

def socket_settings():
    """Socket ayarlarını gösterir ve test eder"""
    print("\nSocket Settings Module:")
    log_message("Current Settings:")
    log_message(f"- Timeout: {TIMEOUT} seconds")
    log_message(f"- Buffer Size: {BUFFER_SIZE} bytes")
    log_message("Testing non-blocking mode with a sample socket...")
    try:
        test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        test_socket.setblocking(False)  # Non-blocking mode
        test_socket.settimeout(TIMEOUT)
        log_message("Non-blocking mode set successfully.")
        test_socket.close()
    except Exception as e:
        log_message(f"Error setting non-blocking mode: {e}")

def error_management():
    """Error Management için ayrı bir modül"""
    print("\nError Management Module:")
    log_message("Checking recent errors from Echo Test...")
    # Echo Test ile bağlantı: log dosyasından son hataları oku
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
            errors = [line.strip() for line in lines if "Error" in line]
            if errors:
                for error in errors[-5:]:  # Son 5 hatayı göster
                    log_message(error)
            else:
                log_message("No recent errors found.")
    except FileNotFoundError:
        log_message("Error: Log file not found yet. Run other modules first.")

def main_menu():
    """Main Menu Section."""
    while True:
        print("\nNetwork Diagnostic Tool")
        print("Choose required job to do:")
        print("1. Local Machine Info")
        print("2. Network Interfaces")
        print("3. Echo Test")
        print("4. IP Address Converter")
        print("5. SNTP Time Sync")
        print("6. Simple Chat Module")
        print("7. Socket Settings")
        print("8. Error Management")
        print("9. Exit")
        
        try:
            job = int(input("Enter your choice: "))
            if job == 1:
                local_machine_info()
            elif job == 2:
                get_network_interfaces()
            elif job == 3:
                run_echo_test_subprocess()
            elif job == 4:
                ipv4_Converter()
            elif job == 5:
                sntp_time_sync()
            elif job == 6:
                run_simple_chat()
            elif job == 7:
                socket_settings()
            elif job == 8:
                error_management()
            elif job == 9:
                log_message("Exiting...")
                break
            else:
                log_message("Invalid choice! Please select a number from the list!")
        except ValueError:
            log_message("Please enter a valid number!")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--server':
        echo_test_Server()
        return
    main_menu()

if __name__ == "__main__":
    main()