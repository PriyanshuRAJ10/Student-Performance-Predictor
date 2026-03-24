document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('predictForm');
    const resultCard = document.getElementById('resultCard');
    const resultTitle = document.getElementById('resultTitle');
    const resultDesc = document.getElementById('resultDesc');
    const resetBtn = document.getElementById('resetBtn');

    form.addEventListener('submit', (e) => {
        e.preventDefault();
        
        // Gather input values
        const hours = parseFloat(document.getElementById('hours').value);
        const attendance = parseFloat(document.getElementById('attendance').value);
        const score = parseFloat(document.getElementById('score').value);

        // Apply Logical Conditions (matching Python script logic)
        let passed = false;
        let reason = "";

        if (hours >= 5 && attendance >= 70 && score >= 50) {
            passed = true;
            reason = `Excellent habits! With ${hours} hours of study, ${attendance}% attendance, and a solid baseline score, you're on track to pass.`;
        } else if (score >= 80 && attendance >= 60) {
            passed = true;
            reason = `You have strong prior knowledge (Score: ${score}), which compensates for slightly lower attendance/study hours. Pass!`;
        } else if (hours >= 8 && attendance >= 65) {
            passed = true;
            reason = `Your intense dedication (${hours} hours/week) is enough to bridge the gap and secure a pass.`;
        } else {
            passed = false;
            reason = `Warning: Based on the logical model, you are at risk of failing. Consider increasing your study hours to at least 5/week and attendance over 70%.`;
        }

        // Show Results
        resultCard.classList.remove('hidden');
        // Small delay to allow reflow for opacity transition
        setTimeout(() => {
            resultCard.classList.add('visible');
            
            if(passed) {
                resultCard.classList.remove('fail');
                resultCard.classList.add('pass');
                resultTitle.innerText = "PASS! 🎉";
            } else {
                resultCard.classList.remove('pass');
                resultCard.classList.add('fail');
                resultTitle.innerText = "FAIL ⚠️";
            }
            
            resultDesc.innerText = reason;
        }, 50);
    });

    resetBtn.addEventListener('click', () => {
        resultCard.classList.remove('visible');
        setTimeout(() => {
            resultCard.classList.add('hidden');
            form.reset();
        }, 400); // match transition duration
    });
});
