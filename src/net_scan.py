import sys
from src.Create_Packet import create_packet
from src.Send_Packet import send_packet
from src.Get_Alive import get_alive
from src.Print_Alive import print_alive

class NetworkScanner:
    def __init__(self,hosts):
        self.hosts = hosts
        for host in self.hosts:
            self.host = host
            self.packet = create_packet(self.host)
            self.answered = send_packet(self.packet)
            if self.answered:
                self.alive_hosts = get_alive(self.answered)
                print_alive(self.alive_hosts)
            else:
                print("No alive hosts found.")
                sys.exit(0)    