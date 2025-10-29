async function predict() {
  const area = document.getElementById("area").value;
  const bedrooms = document.getElementById("bedrooms").value;
  const bathrooms = document.getElementById("bathrooms").value;
  const parking = document.getElementById("parking").value;
  const stories = document.getElementById("stories").value;

  if (!area || !bedrooms || !bathrooms || !parking || !stories) {
    alert("Please fill all fields!");
    return;
  }

  const res = await fetch(
    `http://127.0.0.1:8000/predict?area=${area}&bedrooms=${bedrooms}&bathrooms=${bathrooms}&parking=${parking}&stories=${stories}`
  );

  const data = await res.json();

  document.getElementById("result").innerText = `Predicted Price: ₹${data.predicted_price}`;
}
