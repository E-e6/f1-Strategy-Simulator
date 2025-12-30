def predict_strategy(model, tyre_deg, pit_loss, sc_prob):
    prediction = model.predict([[
        tyre_deg,
        pit_loss,
        sc_prob
    ]])

    return int(prediction[0])