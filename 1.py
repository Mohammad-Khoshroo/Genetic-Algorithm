

    def evl(board):
        board = np.array(board)
        score = 0

        def check_window(window):
            number_of_my = 0
            number_of_enemy = 0
            
            for x in window:
                if x == -1:
                    number_of_my += 1
                else:
                    number_of_enemy += 1
                    
            if number_of_enemy > 0 and number_of_my > 0:
                return 0
        
            if number_of_my > 0:
                if number_of_my == 2:
                    return 10
                if number_of_my == 3:
                    return 100
                if number_of_my == 4:
                    return 1000
                if number_of_my == 5:
                    return 10000
            elif number_of_enemy > 0:
                if number_of_enemy == 2:
                    return -10
                if number_of_enemy == 3:
                    return -100
                if number_of_enemy == 4:
                    return -1000
                if number_of_enemy == 5:
                    return -10000
                
                
            return 0

        # تابع کمکی برای چک کردن همه 5‌تایی‌های متوالی در یک لیست
        def check_line(line):
            line_score = 0
            for i in range(len(line) - 4):
                window = line[i:i+5].tolist()
                line_score += check_window(window)
            return line_score

        # بررسی سطرها
        for row in board:
            score += check_line(row)

        # بررسی ستون‌ها
        for col in board.T:
            score += check_line(col)

        # بررسی مورب‌ها
        for d in range(-1, 2):  # مورب‌های طول حداقل 5
            diag1 = board.diagonal(offset=d)
            diag2 = np.fliplr(board).diagonal(offset=d)
            if len(diag1) >= 5:
                score += check_line(diag1)
            if len(diag2) >= 5:
                score += check_line(diag2)

        return score

    
    def minimax(self,board ,type :bool ,depth):
        
        self.nodes_visited += 1
        
        if depth == 0 :
            return self.evl(board)
            
        if self.game_over:
            return 0    
        
        
        if type == False:
            min_score = float("inf")
            childs = self.get_possible_moves(board,1)
            for child in childs:
                new_board = self.apply_move(board, child, 1)
                if new_board is None:
                    continue
                child_score = self.minimax(new_board,True,depth-1)
                
                if min_score > child_score:
                    min_score = child_score
            return min_score 
        
        else:
            max_score = -float("inf")
            childs = self.get_possible_moves(board,-1)
            for child in childs:
                new_board = self.apply_move(board, child, -1)
                if new_board is None:
                    continue
                child_score = self.minimax(new_board,False,depth-1)
                if max_score < child_score:
                    max_score = child_score
            return max_score 
                          
            
        
    def get_computer_move(self):
        start_time = time.time()
        best_move = None
        best_value = -inf

        
        moves = self.get_possible_moves(self.board, -1)
        if not moves:
            return None
        best_move = moves[0]

        for move in moves:
            if self.game_over:
                break
            new_board = self.apply_move(self.board, move, -1)
            if new_board is None:
                continue

            try:
                value = self.minimax(self.board, False, self.depth - 1)
                
            except:
                value = -inf

            if value > best_value:
                best_value = value
                best_move = move


        
        if self.print == True:
            print(f"Move took {time.time()-start_time:.2f}s, nodes visited: {self.nodes_visited}")
        self.nodes_visited = 0
        return best_move