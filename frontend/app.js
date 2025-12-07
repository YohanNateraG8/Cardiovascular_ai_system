async function predecir() {
    const age        = parseFloat(document.getElementById("age").value);
    const gender     = parseInt(document.getElementById("gender").value);
    const height     = parseFloat(document.getElementById("height").value);
    const weight     = parseFloat(document.getElementById("weight").value);
    const ap_hi      = parseFloat(document.getElementById("ap_hi").value);
    const ap_lo      = parseFloat(document.getElementById("ap_lo").value);
    const cholesterol= parseInt(document.getElementById("cholesterol").value);
    const gluc       = parseInt(document.getElementById("gluc").value);
    const smoke      = parseInt(document.getElementById("smoke").value);
    const alco       = parseInt(document.getElementById("alco").value);
    const active     = parseInt(document.getElementById("active").value);

    // Validaciones simples (puedes agregar más si quieres)
    if (age <= 0) {
        alert(" Error: La edad debe ser mayor que 0.");
        return;
    }
    if (gender !== 1 && gender !== 2) {
        alert(" Error: Sexo debe ser 1 (Hombre) o 2 (Mujer).");
        return;
    }

    const payload = {
        age: age,
        gender: gender,
        height: height,
        weight: weight,
        ap_hi: ap_hi,
        ap_lo: ap_lo,
        chol: cholesterol, 
        gluc: gluc,
        smoke: smoke,
        alco: alco,
        active: active
    };

    try {
        const resp = await fetch("http://127.0.0.1:8000/predecir", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(payload)
        });

        if (!resp.ok) {
            throw new Error("Respuesta no OK del backend");
        }

        const data = await resp.json();

        const prob = (data.probabilidad_enfermedad * 100).toFixed(2);

        document.getElementById("resultado").innerHTML = `
            <p><strong>Probabilidad de enfermedad:</strong> ${prob} %</p>
            <p><strong>Nivel de riesgo:</strong> ${data.nivel_riesgo}</p>
            <p><strong>Predicción binaria (umbral ${data.umbral_usado}):</strong> 
                ${data.prediccion === 1 ? "Riesgo relevante" : "Sin riesgo significativo"}
            </p>
        `;

    } catch (err) {
        console.error(err);
        document.getElementById("resultado").innerHTML = `
            <p style="color:red;">Error al conectar con el backend.</p>
        `;
    }
}
