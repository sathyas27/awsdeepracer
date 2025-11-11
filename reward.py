import math

def reward_function(params):
    # Read input parameters
    track_width = params['track_width']
    distance_from_center = params['distance_from_center']
    speed = params['speed']
    steering = abs(params['steering_angle'])
    all_wheels_on_track = params['all_wheels_on_track']
    heading = params['heading']
    waypoints = params['waypoints']
    closest_waypoints = params['closest_waypoints']

    # Default reward
    reward = 1e-3  # minimal reward if something goes wrong

    if not all_wheels_on_track:
        return reward

    # ---------------------
    # 1. CENTERING REWARD
    # ---------------------
    marker_1 = 0.1 * track_width
    marker_2 = 0.25 * track_width
    marker_3 = 0.5 * track_width

    if distance_from_center <= marker_1:
        centering_reward = 1.0
    elif distance_from_center <= marker_2:
        centering_reward = 0.5
    elif distance_from_center <= marker_3:
        centering_reward = 0.1
    else:
        centering_reward = 1e-3

    # ---------------------
    # 2. SPEED REWARD
    # ---------------------
    # Encourage higher speed but discourage it on sharp turns
    # (steering > 15° usually means a turn)
    if steering < 10:
        speed_reward = speed / 4.0  # assuming max speed ~4 m/s
    else:
        speed_reward = 0.5 * (speed / 4.0)

    # ---------------------
    # 3. DIRECTION ALIGNMENT
    # ---------------------
    next_point = waypoints[closest_waypoints[1]]
    prev_point = waypoints[closest_waypoints[0]]

    # Calculate direction in radians
    track_direction = math.degrees(math.atan2(next_point[1] - prev_point[1],
                                              next_point[0] - prev_point[0]))
    direction_diff = abs(track_direction - heading)
    if direction_diff > 180:
        direction_diff = 360 - direction_diff

    # Reward keeping the car aligned with the track
    if direction_diff < 10.0:
        direction_reward = 1.0
    else:
        direction_reward = 0.5

    # ---------------------
    # 4. FINAL REWARD
    # ---------------------
    reward = (0.4 * centering_reward) + (0.4 * speed_reward) + (0.2 * direction_reward)
    return float(reward)
