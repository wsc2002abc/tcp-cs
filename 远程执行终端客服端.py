
import json
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 8081))

while True:
    cmd = input('请输入终端命令>>>').strip()
    if not cmd:
        continue
    if cmd == 'exit':
        break
    client.send(cmd.encode('GBK'))
    header_size = int(client.recv(4).decode('GBK'))
    header_json = client.recv(header_size).decode('GBK')
    header = json.loads(header_json)
    print(header)
    data_size = header['file_size']
    recv_size = 0
    data = b''
    while recv_size < data_size:
        res = client.recv(1024)
        recv_size+=len(res)
        data+=res

        print(data.decode('GBK'))
        print(len(data))
client.close()
