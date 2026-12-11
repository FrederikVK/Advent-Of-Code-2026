WAYPOINTS = "roygbv"

def get_dist_to_color(waypoints: str) -> dict[str, int]:
    return {w: i for i, w in enumerate(waypoints)} | {waypoints[0]: 6}

def travel(program: str) -> int:
    res = 0
    _waypoints = WAYPOINTS
    for color in program:
        dist_to_color = get_dist_to_color(_waypoints)
        dist = dist_to_color[color]
        res += dist
        _waypoints = _waypoints[dist:] + _waypoints[:dist]

    return res

def rearrange(program: str) -> str:
    prio_order = (WAYPOINTS[1:] + WAYPOINTS[:1])[::-1]
    return "".join(sorted(program,key=prio_order.index))

with open("FRKR/day2/input.txt", encoding='utf-8') as file:
    PROGRAM = file.read()

if __name__ == "__main__":
    assert travel("obbvb") == 16
    assert travel("roygbv") == 11
    assert travel("vbgyor") == 30
    assert travel("vvvvvv") == 35
    print(travel(PROGRAM))

    assert travel(rearrange("rybryb")) == 32
    assert travel(rearrange("groovyyoyo")) == 55
    assert travel(rearrange("roygbvroygbvroygbv")) == 103
    print(travel(rearrange(PROGRAM)))