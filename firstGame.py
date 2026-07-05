import tkinter as tk
import pygame
import random

# ---------------- MENU CONTROL ----------------
def show_menu():
    root.deiconify()

def hide_menu():
    root.withdraw()

# ---------------- GAME 1: GUESS NUMBER ----------------
def guess_number():
    hide_menu()
    pygame.init()
    screen = pygame.display.set_mode((500, 400))
    font = pygame.font.Font(None, 40)

    number = random.randint(1, 20)
    user_input = ""
    message = "Guess 1-20"

    while True:
        screen.fill((25, 25, 25))
        screen.blit(font.render(message, True, (255,255,255)), (120, 120))
        screen.blit(font.render(user_input, True, (0,255,0)), (200, 200))
        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                show_menu()
                return

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_RETURN:
                    if user_input.isdigit():
                        guess = int(user_input)
                        if guess == number:
                            message = "Correct!"
                        elif guess < number:
                            message = "Too Low"
                        else:
                            message = "Too High"
                    user_input = ""
                elif e.key == pygame.K_BACKSPACE:
                    user_input = user_input[:-1]
                else:
                    user_input += e.unicode

# ---------------- GAME 2: MEMORY GAME ----------------
def memory_game():
    hide_menu()
    pygame.init()
    screen = pygame.display.set_mode((400, 400))
    font = pygame.font.Font(None, 60)

    numbers = list(range(1, 9)) * 2
    random.shuffle(numbers)

    revealed = [False]*16
    first = None

    def draw():
        screen.fill((0,0,0))
        for i in range(16):
            x = (i % 4)*100
            y = (i // 4)*100
            if revealed[i]:
                text = font.render(str(numbers[i]), True, (255,255,255))
                screen.blit(text, (x+30, y+20))
            else:
                pygame.draw.rect(screen,(100,100,100),(x,y,100,100))
        pygame.display.update()

    while True:
        draw()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                show_menu()
                return

            if e.type == pygame.MOUSEBUTTONDOWN:
                x,y = pygame.mouse.get_pos()
                i = (y//100)*4 + (x//100)

                if not revealed[i]:
                    revealed[i] = True
                    if first is None:
                        first = i
                    else:
                        if numbers[first] != numbers[i]:
                            pygame.time.wait(500)
                            revealed[first] = False
                            revealed[i] = False
                        first = None

# ---------------- GAME 3: SHOOTER ----------------
def shooter():
    hide_menu()
    pygame.init()
    screen = pygame.display.set_mode((500, 400))
    font = pygame.font.Font(None, 36)
    big_font = pygame.font.Font(None, 60)

    player_x = 250
    bullets = []
    enemies = [[random.randint(0, 480), random.randint(-300, -40)] for _ in range(5)]

    score = 0
    lives = 3

    clock = pygame.time.Clock()
    game_over = False

    while True:
        screen.fill((0, 0, 0))

        if not game_over:
            # Player
            player_rect = pygame.Rect(player_x, 350, 40, 20)
            pygame.draw.rect(screen, (0, 255, 0), player_rect)

            # Bullets
            for b in bullets[:]:
                b[1] -= 7
                pygame.draw.rect(screen, (255, 255, 0), (b[0], b[1], 5, 10))
                if b[1] < 0:
                    bullets.remove(b)

            # Enemies
            for en in enemies:
                en[1] += 3
                enemy_rect = pygame.Rect(en[0], en[1], 20, 20)
                pygame.draw.rect(screen, (255, 0, 0), enemy_rect)

                # Enemy hits player
                if enemy_rect.colliderect(player_rect):
                    lives -= 1
                    en[0] = random.randint(0, 480)
                    en[1] = random.randint(-200, -40)

                # Respawn if off screen
                if en[1] > 400:
                    en[0] = random.randint(0, 480)
                    en[1] = random.randint(-200, -40)

            # Bullet collision
            for b in bullets[:]:
                bullet_rect = pygame.Rect(b[0], b[1], 5, 10)
                for en in enemies:
                    enemy_rect = pygame.Rect(en[0], en[1], 20, 20)
                    if bullet_rect.colliderect(enemy_rect):
                        bullets.remove(b)
                        en[0] = random.randint(0, 480)
                        en[1] = random.randint(-200, -40)
                        score += 1
                        break

            # UI
            screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (10,10))
            screen.blit(font.render(f"Lives: {lives}", True, (255,0,0)), (400,10))

            # Game over check
            if lives <= 0:
                game_over = True

        else:
            # GAME OVER SCREEN
            screen.blit(big_font.render("GAME OVER", True, (255,0,0)), (120,150))
            screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (180,220))
            screen.blit(font.render("Press ESC to return", True, (200,200,200)), (120,260))

        pygame.display.update()
        clock.tick(60)

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                show_menu()
                return

            if e.type == pygame.KEYDOWN:
                if not game_over:
                    if e.key == pygame.K_LEFT:
                        player_x -= 20
                    if e.key == pygame.K_RIGHT:
                        player_x += 20
                    if e.key == pygame.K_SPACE:
                        bullets.append([player_x + 20, 350])
                else:
                    if e.key == pygame.K_ESCAPE:
                        pygame.quit()
                        show_menu()
                        return


# ---------------- GAME 4: TIC TAC TOE ----------------
def tic_tac_toe():
    hide_menu()
    pygame.init()
    screen = pygame.display.set_mode((300,350))
    board = [""]*9
    player = "X"
    font = pygame.font.Font(None,80)
    small_font = pygame.font.Font(None,30)

    def reset():
        nonlocal board, player
        board = [""]*9
        player = "X"

    def draw():
        screen.fill((0,0,0))

        for i in range(1,3):
            pygame.draw.line(screen,(255,255,255),(0,i*100),(300,i*100))
            pygame.draw.line(screen,(255,255,255),(i*100,0),(i*100,300))

        for i in range(9):
            if board[i]:
                screen.blit(font.render(board[i],True,(255,255,255)),
                            ((i%3)*100+30,(i//3)*100+10))

        pygame.draw.rect(screen,(50,50,50),(20,310,100,30))
        pygame.draw.rect(screen,(50,50,50),(180,310,100,30))

        screen.blit(small_font.render("Restart",True,(255,255,255)),(30,315))
        screen.blit(small_font.render("Back",True,(255,255,255)),(210,315))

        pygame.display.update()

    while True:
        draw()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                show_menu()
                return

            if e.type == pygame.MOUSEBUTTONDOWN:
                x,y = pygame.mouse.get_pos()

                if 20<=x<=120 and 310<=y<=340:
                    reset()

                elif 180<=x<=280 and 310<=y<=340:
                    pygame.quit()
                    show_menu()
                    return

                elif y<300:
                    i = (y//100)*3 + (x//100)
                    if board[i]=="":
                        board[i]=player
                        player = "O" if player=="X" else "X"

# ---------------- GAME 5: Calculator ----------------
def calculator():
    win = tk.Toplevel(root)
    win.title("Calculator")

    entry = tk.Entry(win)
    entry.pack()

    def calc():
        try:
            result.set(eval(entry.get()))
        except:
            result.set("Error")

    result = tk.StringVar()

    tk.Button(win, text="=", command=calc).pack()
    tk.Label(win, textvariable=result).pack()

# ---------------- GAME 6: Password_Checker ----------------
def password_checker():
    win = tk.Toplevel(root)
    win.title("Password")

    entry = tk.Entry(win, show="*")
    entry.pack()

    label = tk.Label(win)
    label.pack()

    def check():
        l = len(entry.get())
        if l < 5:
            label.config(text="Very Easy")
        elif l < 7:
            label.config(text="Easy")
        elif l < 10:
            label.config(text="Medium")
        elif l < 15:
            label.config(text="Strong")
        else:
            label.config(text="Very Strong")

    tk.Button(win, text="Check", command=check).pack()

# ---------------- GAME 7: QUIZ ----------------
def quiz():
    win = tk.Toplevel(root)
    win.title("Quiz")

    questions = [
        ("Capital of France?", "Paris"),
        ("500+100?", "600"),
        ("Color of sky?", "Blue"),
        ("Capital of Japan?", "Tokyo"),
        ("Creator of this Game?", "Savda")
    ]

    score = 0
    q_index = 0

    def next_q():
        nonlocal q_index, score
        if entry.get().lower() == questions[q_index][1].lower():
            score += 1
        q_index += 1

        if q_index >= len(questions):
            label.config(text=f"Score: {score}")
            entry.pack_forget()
            btn.pack_forget()
        else:
            label.config(text=questions[q_index][0])
            entry.delete(0, tk.END)

    label = tk.Label(win, text=questions[0][0])
    label.pack()

    entry = tk.Entry(win)
    entry.pack()

    btn = tk.Button(win, text="Next", command=next_q)
    btn.pack()


# ---------------- MAIN MENU ----------------
root = tk.Tk()
root.title("Savda's Ultimate Game 🎮")
root.geometry("400x600")

tk.Label(root, text="Savda's GAME", font=("Arial",20)).pack(pady=20)

buttons = [
    ("Guess Number", guess_number),
    ("Memory Game", memory_game),
    ("Shooter", shooter),
    ("Tic Tac Toe", tic_tac_toe),
    ("Calculator", calculator),
    ("Password", password_checker),
    ("Quiz", quiz)
]

for text, func in buttons:
    tk.Button(root, text=text, width=25, height=2, command=func).pack(pady=5)

root.mainloop()