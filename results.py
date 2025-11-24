<!doctype html>
<html>
<head>
    <title>Color Results</title>
    <style>
        .color-block {
            width: 150px;
            height: 100px;
            border: 1px solid #333;
            padding: 10px;
            margin: 10px;
            text-align: center;
            box-shadow: 2px 2px 5px rgba(0,0,0,0.2);
            display: inline-block;
        }
    </style>
</head>
<body>
    <h1>Common Colors in {{ original_filename }}</h1>

    {% if colors %}
        <p>Found {{ colors|length }} most common colors:</p>

        <div style="display: flex; flex-wrap: wrap;">
        {% for color_rgb, count in colors %}
            {# Unpack the RGB tuple #}
            {% set r, g, b = color_rgb %}

            {# Convert RGB to Hex for display #}
            {% set hex_color = '%02x%02x%02x' | format(r, g, b) %}

            <div class="color-block" style="background-color: rgb({{ r }}, {{ g }}, {{ b }});">
                <strong>RGB:</strong> ({{ r }}, {{ g }}, {{ b }})<br>
                <strong>HEX:</strong> #{{ hex_color.upper() }}<br>
                <small>Count: {{ count }} pixels</small>
            </div>
        {% endfor %}
        </div>
    {% else %}
        <p>Could not process image or no colors found. Ensure the uploaded file is a valid image (PNG, JPG, GIF).</p>
    {% endif %}

    <p><a href="/">Upload another image</a></p>
</body>
</html>
