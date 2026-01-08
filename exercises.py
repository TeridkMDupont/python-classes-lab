class Game():
  def __init__(self):
    self.turn = "X"
    self.tie = False
    self.winner = None
    self.board = {
        'a1': None, 'b1': None, 'c1': None,
        'a2': None, 'b2': None, 'c2': None,
        'a3': None, 'b3': None, 'c3': None,
    }
  # def play_game(self):
  #   print("Welcome to Tic-Tac-Toe!")

  def print_board(self):
    b = self.board
    print(f"""
          A   B   C
      1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
          ----------
      2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
          ----------
      3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
    """)
  def print_message(self):
    ## If there is a tie: print("Tie game!")
    if self.tie:
      print("Tie game!")
    ## If there is a winner: print(f"{self.winner} wins the game!")
    elif self.winner is not None:
      print(f"{self.winner} wins the game!")
    ## Otherwise: print(f"It's player {self.turn}'s turn!")
    else:
      print(f"It's player {self.turn}'s turn!")

  def render(self):
    # Call upon print_board
    self.print_board()
    ## Call upon print_message
    self.print_message()

  def get_move(self):
    while True:
      # prompt user for input
      move = input(f"Enter a valid move (example: A1):").lower()
      # If the input is valid, update the board and break the loop
      if move not in self.board:
        print("That is not a valid space. Try again.")
        continue
      # otherwise, print a message notifying the user of the invalid input and allow the loop to continue
      if self.board[move] is not None:
        print("That space is already taken. Choose a different space.")
        continue

      return move

  def check_for_winner(self):
    winning_combos = [
        ('a1', 'a2', 'a3'),
        ('b1', 'b2', 'b3'),
        ('c1', 'c2', 'c3'),
        ('a1', 'b1', 'c1'),
        ('a2', 'b2', 'c2'),
        ('a3', 'b3', 'c3'),
        ('a1', 'b2', 'c3'),
        ('c1', 'b2', 'a3'),
    ]

    for combo in winning_combos:
      a, b, c = combo
      if (
          self.board[a] == self.turn and
          self.board[b] == self.turn and
          self.board[c] == self.turn
        ):
        self.winner = self.turn
        return 
        
  def check_for_tie(self):
    board_full = all(value is not None for value in self.board.values())

    if board_full and self.winner is None:
      self.tie = True

  def switch_turn(self):
    turns = {
      'X':'O',
      'O':'X'
    }
    self.turn = turns[self.turn]

  def play_game(self):
    print("Shall we play a game?")
  # While there is no winner or tie
    while not self.winner and not self.tie:
       # render
      self.render()
      # get player input
      move = self.get_move()
      self.board[move] = self.turn
      # check for a winner
      self.check_for_winner()
      # check for a tie
      self.check_for_tie()
      # switch turns..repeat until there is a winner or tie
      if not self.winner and not self.tie:
        self.switch_turn()
    # Outside the loop, render state at the end of a game
    self.render()

game = Game()

game.play_game()




      




