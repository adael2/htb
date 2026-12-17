import socket, re

HOST = '' # The server's hostname or IP address
PORT = 1 # The port used by the server

def solve():
    # Create a socket connection to the server
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    s.settimeout(10)  # Set a timeout for socket operations

    # Function to receive data from the server until a prompt is detected
    def get_data():
            data = b""
            while True:
                try:
                    chunk = s.recv(4096)
                    if not chunk:
                        break
                    data += chunk
                    if data.endswith(b"> "):
                        break
                except socket.timeout:
                    break
            return data.decode("utf-8", errors="replace")

    # Receive the initial introduction from the server
    intro = get_data()
    print(intro)

    s.sendall(b"1\n")  # Choose option 1 to start the game

    # Receive the game instructions, 
    # which may include the number of players and the dice rolls.
    # We use a loop to continuously receive data until we have enough 
    # information to determine the winner.
    while True:
        # Receive the round data from the server, 
        # the data may include the number of players and their dice rolls.
        # After sending the answer, we will receive the next round data or the final result.
        round_data = get_data()
        print(round_data)

        # Extract the number of players from the round data
        players = re.findall(r'Player (\d+):', round_data)
        if players:
            total_players = len(players)
        else:
            print("Could not determine the number of players.")
            break

        # Extract the dice results for each player
        dice_results = {}
        for player in range(total_players):
            match = re.search(r'Player {}: ([\d\s]+)'.format(player + 1), round_data)
            if match:
                dice_results[player + 1] = list(map(int, match.group(1).strip().split()))
            else:
                print(f"Could not find dice results for Player {player + 1}.")
                break

        # Calculate the sum of dice for each player
        dice_sums = {player: sum(dice) for player, dice in dice_results.items()}
        
        # Determine the winner
        max_score = max(dice_sums.values())
        # In case of a tie, the last player with the highest number wins.
        winner = [player for player, score in dice_sums.items() if score == max_score][-1]

        # Send the answer to the server
        print(f"Sending answer: {winner}")
        s.sendall(f"{winner}\n".encode())

if __name__ == "__main__":
    solve()