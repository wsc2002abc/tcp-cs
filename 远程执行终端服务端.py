
import json
import socket
import subprocess

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(('127.0.0.1', 8081))
server.listen(5)

while True:
    conn, addr = server.accept()
    while True:
        try:
            cmd = conn.recv(1024)
        except:
            break
        if not cmd:
            break

        obj = subprocess.Popen(
            cmd.decode('GBK'),
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        out_res = obj.stdout.read()
        err_res = obj.stderr.read()
        data_size = len(out_res)+len(err_res)
        header = {
            'file_name':'a.mp4',
            'file_size':data_size,
            'md5':'asdkjhferaihfkadjf'
        }
        header_json = json.dumps(header)
        header_bytes = header_json.encode('GBK')
        header_h = bytes(str(len(header_bytes)),'GBK').zfill(4)
        print(header_h)
        print(header_bytes)
        conn.send(header_h)
        conn.send(header_bytes)
        conn.send(out_res)
        conn.send(err_res)
    conn.close()
