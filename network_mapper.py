import socket
import argparse
from rich.console import Console
from datetime import datetime
from rich.panel import Panel
from rich.table import Table
def Port_Scanner():
    consle=Console()
    pares=argparse.ArgumentParser(description="Port Scanning",
                                  epilog="ex: -i google.com")
    pares.add_argument(
        "-i","--ip",
        dest="target_ip",
        type=str,
        required=True,
        help="i (ip) ex: google.com"
    )
    pares.add_argument(
        "-p","--port",
        dest="target_port",
        default=None,
        type=int,
        help="enter port[21,80,443,22]"
    )
    aregs=pares.parse_args()

    table=Table(title=f"Ropet for {aregs.target_ip}")
    table.add_column("Port",style="cyan")
    table.add_column("status",justify="center")
    table.add_column("Service/Banner",style="magenta")
    table.add_column("Banner")

    if aregs.target_port is None:
        port_list=[21,22,80,443,3389,8080]
        print(f"Scanning default ports on {aregs.target_ip}...")
    else:
        port_list=[aregs.target_port]
        print(f" Scanning port {aregs.target_port} on {aregs.target_ip}...")
    t1=datetime.now()
    for p in port_list:
        s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        s.settimeout(1)
        relyt=s.connect_ex((aregs.target_ip,p))
        print(f"Scanning the port...{p}")
        if relyt==0:
            try:
                service_name=socket.getservbyport(p)
            except:
                service_name="Unknown"
                port_info=f"{p}({service_name})"
            try:
                s.send(b"HEAD / HTTP/1.0\r\n\r\n")
                banner=s.recv(1024).decode().strip()
                if not banner: banner = "(No Data)"
            except:
                banner="(No Banner)"
            table.add_row(
                str(p),
                "[bold red] Open[/bold red]",
                service_name,
                banner[:50]
            )
        else:
            print("cloesd port")
            table.add_row(str(p),"[bold red] Closed[/bold red]","-", "-")
        s.close()
    consle.print(table)
    t2=datetime.now()
    total_time=t2-t1
    consle.print(f"\n[bold yellow]⏱️  Scan completed in: {total_time}[/bold yellow]")
if __name__=="__main__":
    Port_Scanner()

    