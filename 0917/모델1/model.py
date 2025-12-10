# --- 시간대 구간화 ---
def map_30min_time_to_range(time_str):
    try:
        h, m = map(int, time_str.split(':'))
        hour_float = h + m / 60
    except:
        return None

    if 0 <= hour_float < 9:
        return "첫차~09시"
    elif 9 <= hour_float < 18:
        return "09시~18시"
    else:
        return "18시~막차"
    
# --- 입력 시간 정규화 ('10시' -> '10:00') ---
def normalize_time_input(time_str):
    time_str = time_str.strip()
    if "시" in time_str:
        hour = time_str.replace("시","").zfill(2)
        return f"{hour}:00"
    return time_str

df_long['시간대'] = df_long['시간'].apply(map_30min_time_to_range)

# --- 예측 함수 ---
def predict_delay(line, direction, time_input):
    line = line.strip()
    direction = direction.strip()
    time_str = normalize_time_input(time_input)

    time_range = map_30min_time_to_range(time_str)
    if time_range is None:
        return "시간 입력 오류: '10시' 또는 'HH:MM' 형태로 입력해주세요 (예: 10시, 15:30)"

    try:
        X_new = [[
            le_line.transform([line])[0],
            le_dir.transform([direction])[0],
            le_time.transform([time_range])[0]
        ]]
        prob = clf.predict_proba(X_new)[0][1]
        pred_class = clf.predict(X_new)[0]

        if pred_class==0:
            return f"{line} {direction} {time_str} → 지연 없음 (확률 {prob:.2f})"
        else:
            return f"{line} {direction} {time_str} → 지연 발생 (확률 {prob:.2f}), 예상 지연시간 약 {mean_delay:.2f}분"

    except ValueError as e:
        return f"입력값 오류: {e}\n가능한 노선: {list(df_long['노선'].unique())}\n가능한 방향: {list(df_long['방향'].unique())}"
