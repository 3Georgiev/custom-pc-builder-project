def format_value(field, value):
    if value is None:
        return "N/A"

    if field == "integrated_gpu" or field == "modular":
        return "Yes" if value == 1 else "No"

    if field in ["vram", "capacity_gb"]:
        return f"{value} GB"

    if field in ["speed_mhz"]:
        return f"{value} MHz"

    if field in ["reading_speed", "writing_speed"]:
        return f"{value} MB/s"

    if field == "radiator_size_mm":
        return f"{value} mm" if value != 0 else "N/A"

    if field == "height_mm" and value == 0:
        return "N/A" 

    return value
