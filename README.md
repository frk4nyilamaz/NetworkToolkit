Network Diagnostic and Tool Package Project

## Purpose 
    This project is developed for Network Diagnostic for Network Programming lecture.
I have gained hands-on experience on a basic socket programming, network diagnostics, time synchronization, and error management.
In this project small applications (such as machine information extraction, echo testing, SNTP client, socket settings, and error management), which are developed separately, are integreated to create a comprehensive network diagnostic tool

## What is inside 
 **Machine Info**: Hostname, IP, network interfaces
 **Echo Test**: Basic Server-client connection test.
 **IP Converter**: Converting ipV4 to binary.
 **SNTP Time**: Comparing the local time with the time that is taken from internet.
 **Chat**: Server-client messaging, simple chat.
 **Socket Settings**: Timeout, buffer, blocking setting.
 **Error COntrol**: Logging the errors.

## Requirements
 **Python** You need to have 3.6+ if do not have download link: (https://www.python.org/downloads/)
 **Libs** psuitl,socket, subprocess, time, sys, struct, random
 **Operating System** Windows 

# How to Run 
    -> download the project,
    -> go to the directory of the project "cd ..."
    -> open a terminal on the directory 
    -> install required library:
        pip install psutil
    -> type "python main.py"

# The Main Menu looks like this:
    Network Diagnostic Tool
    Choose required job to do:
    1. Local Machine Info
    2. Network Interfaces
    3. Echo Test
    4. IP Address Converter
    5. SNTP Time Sync
    6. Simple Chat Module
    7. Socket Settings
    8. Error Management
    9. Exit
    Enter your choice:

    Here program wants you to do a choise between 1-9
    1 and 2 work in a straightforward way
    3rd option runs a server in a separate terminal and tests connectivity with a client.
    4th option requires an input from user to find the provided IP address's hexadecimal fomrat.
    5th Option copmares the local hour and the time from internet and tells how good is the machine time 
    6th option is a simple chat module. To run this you have to pen a new terminal and on first terminal choose wheter 'c' as Client or 's' for Server, on the other terminal you have to choose the other one. In the end from Client terminal type your message and you will see the message from the Server terminal vise versa.
    7th option provides the settings about the whole project.
    8th option checks the recent errors that happened during the program, especially from the Echo Test. It reads the log file created by other modules and shows the last few errors (like connection problems or timeouts). If no log file exists yet, it tells you to run other options first.
    And for last 9th option kills the program

# Modules
    1.Local Machine Info:
        - Returns Hostname and IP 
        - Log file : network_diagnostc_log.txt
    2.Network Interface:
        - Network Interfaces like MAC, IP
        - Log file : network_diagnostc_log.txt
    3.Echo Test:
        - Tests connection with a server and client
        - Sends a message as "Test Message" and checks if it comes back truly.
        - Log file: network_diagnostic_log.txt
    4. IP Address Converter:
        - Takes an IP from user and turns it into binary and hex format
        - Log file: network_diagnostic_log.txt
    5. SNTP Time Sync:
        - Seeks time from the internet and compares it to local machine's
        - Tells if clock off
        - Log file: network_diagnostic_log.txt
    6. Simple Chat:
        - Lets you chat between server and client
        - Pick 's' for server or 'c' for client on two terminals
        - Log file: chat_<random_id>.txt
    7. Socket Settings:
        - Shows timeout (10s) and buffer size (2048 bytes)
        - Tests on non-blocking mode
        - Log file: network_diagnostic_log.txt
    8. Error Management:
        - Looks at recent errors from the log fike
        - Shows last few errors
        - Log file: network_diagnostic_log.txt

# Settings
    - Timeout: 10 second (TIMEOUT)
    - Buffer: 2048 byte (BUFFER_SIZE)
    - Log: network_diagnostic_log.txt


# Example
    Echo Test
    1. Server: 3, s
    2. Client (terminal): 3, c
    3. Check log file.

    Chat
    1. Server: 6, s
    2. Client: 6, c
    3. start messaging, see the log from chat_<id>.txt

# Files:
    - network_diagnostic_log.txt: General logs, based on SNTP time.
    - chat_<random_id>.txt: Chat logs.

# Notes
    - For 6th oprion Server AND Client has to be in the same Network.
    - If SNTP fails local time returns.

Prepared by Furkan Yılmaz
Student No: 210101152
Date :      19/03/2025 

University of Adana Alparslan Türkeş Science and Technology
Computer Science Major 

License: For educationla purpose only