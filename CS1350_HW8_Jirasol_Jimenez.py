def practice_3_complete_pattern():
    """
    Practice with try-except-else-finally
    """
    print("\n" + "="*50)
    print("EXERCISE 3: Complete Exception Pattern")
    print("="*50)
# TODO 1: File processor with complete error handling

def process_file(filename):
    """
    Read file, process content, ensure file is closed.
    Return processed content or None.
    """
    file = None
    try:
        # TODO: Open file
        file = open(filename, "r")
    except FileNotFoundError:
        # TODO: Handle missing file
        print(f"File not found: {filename}")
    except PermissionError:
# TODO: Handle permission issues
        print(f"Permission denied: {filename}")
    else:
        print(f"Successfully opened: {filename}")
        # TODO: Process file content (only if opened successfully)
        pass
    finally:
        # TODO: Ensure file is closed
        if file:
            file.close()
# Test with different scenarios
test_files = ["exists.txt", "missing.txt", "/root/file"]
for filename in test_files:
    result = process_file(filename)
    print(f"Processing '{filename}': {result}")
# TODO 2: Resource manager
class ResourceManager:
    def __init__(self, name):
        self.name = name
        self.resource = None

    def acquire(self):
        """Acquire resource - might fail."""
        # TODO: Implement with possible RuntimeError
        pass

    def release(self):
        """Release resource - must always happen."""
        # TODO: Implement cleanup
        pass

    def use(self):
        """Use resource - only if acquired."""
        # TODO: Implement usage
        pass

# Test resource management
rm = ResourceManager("Database")
# TODO: Use try-except-else-finally to manage resource
# Run the practice
practice_3_complete_pattern()

def practice_2_custom_exceptions():
    """
    Practice creating and using custom exceptions
    """
    print("\n" + "="*50)
    print("EXERCISE 5: Custom Exceptions")
    print("="*50)
# TODO 1: Create custom exceptions
class GameError(Exception):
    """Base class for game exceptions."""
    pass

class InvalidMoveError(GameError):
    """Invalid game move."""
    # TODO: Add __init__ with position and reason
    def __init__(self, position, reason):
        self.position = position
        self.reason = reason
        super().__init__(f"{reason}: {position}")

class GameOverError(GameError):
    """Game has ended."""
    # TODO: Add __init__ with winner
    def __init__(self, winner):
        self.winner = winner
        super().__init__(f"Game over. Winner: {winner}")

# TODO 2: Use custom exceptions
class TicTacToe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.game_over = False
        self.winner = None

    def make_move(self, row, col):
        if self.game_over:
            raise GameOverError(self.winner)
        if not (0 <= row < 3 and 0 <= col < 3):
            raise InvalidMoveError((row, col), "Out of bounds")
        if self.board[row][col] != ' ':
            raise InvalidMoveError((row, col), "Already taken")

        self.board[row][col] = self.current_player
        if self.check_winner():
            self.game_over = True
            self.winner = self.current_player
        else:
            self.current_player = 'O' if self.current_player == 'X' else 'X'

    def check_winner(self):
        if any(all(self.board[r][c] == self.current_player for c in range(3)) for r in range(3)):
            return True
        
        # TODO: Raise GameOverError if game_over is True
        # TODO: Raise InvalidMoveError if position is taken
        # TODO: Raise InvalidMoveError if position is out of bounds
        pass
# Test the game
game = TicTacToe()
test_moves = [
    (0, 0), # Valid
    (0, 0), # Already taken
    (5, 5), # Out of bounds
]
for row, col in test_moves:
    try:
        game.make_move(row, col)
        print(f" Move ({row}, {col}) Valid")
    except InvalidMoveError as e:
        print(f"❌ Invalid move: {e}")
    except GameOverError as e:
        print(f"🏁 Game over: {e}")
# Run the practice
practice_2_custom_exceptions()

def practice_3_complete_system():
    """
    Build a complete error handling system
    """
    print("\n" + "="*50)
    print("EXERCISE 6: Complete Error Handler")
    print("="*50)
# TODO: Build a file processing system with proper error handling
class FileProcessor:
    def __init__(self):
        self.processed_files = []
        self.failed_files = []

    def process_file(self, filename):
        """
        Process a single file with complete error handling.
        """
        try:
            with open(filename, "r") as f:
                content = f.read()
                # Simulate processing
            print(f"Processing {filename}: {len(content)} characters")
            self.processed_files.append(filename)
        except FileNotFoundError:
            print(f"File not found: {filename}")
            self.failed_files.append(filename)
        except PermissionError:
            print(f"Permission denied: {filename}")
            self.failed_files.append(filename)
        except Exception as e:
            print(f"Unexpected error occurred while processing {filename}: {e}")
            self.failed_files.append(filename)
        finally:
            if 'f' in locals():
                f.close()
    pass

def process_directory(self, directory):
    """
    Process all files in directory, collecting errors.
    """
    try:
        for filename in os.listdir(directory):
            filepath = os.path.join(directory, filename)
            if os.path.isfile(filepath):
                self.process_file(filepath)
    except FileNotFoundError:
        print(f"Directory not found: {directory}")
    except PermissionError:
        print(f"Permission denied: {directory}")

        print( 
            f"successes = len(self.processed_files),"
            f"failures = len(self.failed_files)"
        )
        
    pass
def get_report(self):
    """
    Get processing report.
    """
    return {
        "processed_files": self.processed_files,
        "failed_files": self.failed_files,
        "processed_count": len(self.processed_files),
        "failed_count": len(self.failed_files),
    }
    # TODO: Return summary of processing
pass

with open("valid.txt", "w") as f:
    f.write("This is a valid file.\n")
# Test the processor
processor = FileProcessor()
test_files = [
    "valid.txt",
    "missing.txt",
    "/root/restricted.txt"
]
for filename in test_files:
    processor.process_file(filename)
    report = getattr(
        processor,
        "get_report",
        lambda: {
            "processed_files": processor.processed_files,
            "failed_files": processor.failed_files,
            "processed_count": len(processor.processed_files),
            "failed_count": len(processor.failed_files),
        },
    )()
    print(f"Report: {report}")
# Run the practice
practice_3_complete_system()
