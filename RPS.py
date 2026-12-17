def player(prev_play, opponent_history=[], state={}):
    ideal_response = {'R': 'P', 'P': 'S', 'S': 'R'}

    # Скидання стану на початку нового матчу
    if not prev_play:
        opponent_history.clear()
        state.clear()
        state["my_history"] = []
        state["my_order"] = {}
        state["scores"] = [0, 0, 0, 0]
        state["preds"] = ['R', 'R', 'R', 'R']
    else:
        opponent_history.append(prev_play)
        # Оцінка точності кожної з 4 стратегій за попереднім ходом опонента
        for i in range(4):
            if state["preds"][i] == prev_play:
                state["scores"][i] += 1
            elif ideal_response[prev_play] == state["preds"][i]:
                state["scores"][i] -= 1

    me = state["my_history"]

    # Стратегія 0: пошук повторюваних циклів в історії опонента (ефективно проти quincy)
    pred0 = 'R'
    if len(opponent_history) >= 5:
        pattern = "".join(opponent_history[-4:])
        hist_str = "".join(opponent_history)
        counts = {'R': 0, 'P': 0, 'S': 0}
        start = 0
        while True:
            idx = hist_str.find(pattern, start)
            if idx == -1 or idx + 4 >= len(hist_str):
                break
            counts[hist_str[idx + 4]] += 1
            start = idx + 1
        pred0 = max(counts, key=counts.get)

    # Стратегія 1: контрхід проти бота, що б'є наш попередній хід (kris)
    pred1 = ideal_response[me[-1]] if me else 'P'

    # Стратегія 2: контрхід проти бота, що б'є найчастіший наш хід за останні 10 (mrugesh)
    if me:
        last_ten = me[-10:]
        most_frequent = max(set(last_ten), key=last_ten.count)
        pred2 = ideal_response[most_frequent]
    else:
        pred2 = 'P'

    # Стратегія 3: моделювання 2-грамної матриці переходів наших ходів (abbey)
    my_order = state["my_order"]
    if len(me) >= 2:
        last_two = "".join(me[-2:])
        my_order[last_two] = my_order.get(last_two, 0) + 1
    if me:
        last_move = me[-1]
        potential = [last_move + 'R', last_move + 'P', last_move + 'S']
        predicted_my_next = max(potential, key=lambda k: my_order.get(k, 0))[-1]
        pred3 = ideal_response[predicted_my_next]
    else:
        pred3 = 'P'

    # Вибір стратегії з найвищим поточним рахунком
    state["preds"] = [pred0, pred1, pred2, pred3]
    best_strategy = max(range(4), key=lambda i: state["scores"][i])
    guess = ideal_response[state["preds"][best_strategy]]

    me.append(guess)
    return guess