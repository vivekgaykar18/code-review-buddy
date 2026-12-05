def placement(score):
    if score >= 90:
        if score >= 93:
            if score >= 95:
                if score >= 97:
                    if score >= 99:
                        if score >= 100:
                            return "top"
                    return "A+"
                return "A"
            return "A-"
        return "B+"
    if score >= 80:
        return "B"
    return "C"
