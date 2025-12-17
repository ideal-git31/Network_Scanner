from mac_vendor_lookup import MacLookup
from prettytable import PrettyTable

def print_alive(alive_hosts):
    table = PrettyTable(["IP","MAC","VENDOR"])
    for ip, mac in alive_hosts.items():
        try:
            table.add_row([ip, mac, MacLookup().lookup(mac)])
        except: 
            table.add_row([ip, mac, "UNKNOWN"])   

    print(table)