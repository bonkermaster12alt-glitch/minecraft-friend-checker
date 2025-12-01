from mcstatus import JavaServer
import time

FRIEND_USERNAME = "Teranom"  # Replace with your friend's Minecraft username
SERVER_ADDRESS = "mcpvp.club"
CHECK_INTERVAL = 30  # seconds

def check_friend():
    try:
        server = JavaServer.lookup(SERVER_ADDRESS)
        status = server.status()
        print(f"Server {SERVER_ADDRESS} — online: yes, players_online: {status.players.online}, latency: {status.latency} ms")
        try:
            query = server.query()
            names = query.players.names
            if FRIEND_USERNAME in names:
                print(f"🔥 {FRIEND_USERNAME} is ONLINE! 🔥")
            else:
                print(f"{FRIEND_USERNAME} is not online.")
        except Exception:
            print("Could not get player list. Query may be disabled.")
    except Exception as e:
        print(f"Server {SERVER_ADDRESS} — offline or unreachable. Error: {e}")

if __name__ == "__main__":
    while True:
        check_friend()
        time.sleep(CHECK_INTERVAL)
