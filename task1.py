import sys

def calc_probability(observations):
    prob_cherry_next = 0
    prob_lime_next = 0
    all_cherry_prob = []
    all_lime_prob = []
    all_posteriors = []
    # THE HYPOTHESIS MATRIX IS DEFINED BELOW
    hypotheses = [
        ['h1', 0.10, 1.00, 0.00],
        ['h2', 0.20, 0.75, 0.25],
        ['h3', 0.40, 0.50, 0.50],
        ['h4', 0.20, 0.25, 0.75],
        ['h5', 0.10, 0.00, 1.00]
    ]


    # THIS FOR LOOP IS WHERE WE PERFORM A CALCULATION FOR EACH PROBABILITY
    for observation in observations:
        posteriors = []
        likelihoods = []
        for hypothesis in hypotheses:
            if observation == 'C':
                likelihoods.append(hypothesis[2] * hypothesis[1])
            else:
                likelihoods.append(hypothesis[3] * hypothesis[1])

        total_likelihood = sum(likelihoods)

        # THIS FOR LOOP IS THE 'PER OBSERVATION' CALCULATION, WHICH COMPOUND INTO OUR TOTAL LISTS BELOW
        for i, hypothesis in enumerate(hypotheses):
            hypothesis[1] = likelihoods[i] / total_likelihood
            prob_cherry_next += hypothesis[1] * hypothesis[2]
            prob_lime_next += hypothesis[1] * hypothesis[3]
            posteriors.append(hypothesis[1])
            
        # TOTAL LIST APPENDS  
        all_cherry_prob.append(prob_cherry_next)
        all_lime_prob.append(prob_lime_next)
        all_posteriors.append(posteriors)

    return all_posteriors, all_cherry_prob, all_lime_prob

def main():
    
    if len(sys.argv) > 1:
        observations = sys.argv[1] 
    else:
        observations = ""

    # PROBABILITY CALCULATION FUNCTION CALL
    all_posteriors, all_cherry_prob, all_lime_prob = calc_probability(observations)

    # WRITE TO FILE HERE
    with open('result.txt', 'w') as file:
        file.write(f"Observation sequence Q: {observations}\n")
        file.write(f"Length of Q: {len(observations)}\n\n")
        
        for i, observation in enumerate(observations):
            file.write(f"After Observation {i} = {observation}:\n")
            file.write(f"P(h1 | Q) = {all_posteriors[i][0]:.5f}\n")
            file.write(f"P(h2 | Q) = {all_posteriors[i][1]:.5f}\n")
            file.write(f"P(h3 | Q) = {all_posteriors[i][2]:.5f}\n")
            file.write(f"P(h4 | Q) = {all_posteriors[i][3]:.5f}\n")
            file.write(f"P(h5 | Q) = {all_posteriors[i][4]:.5f}\n")
            file.write(f"Probability that the next candy we pick will be C, given Q: {all_cherry_prob[i]:.5f}\n")
            file.write(f"Probability that the next candy we pick will be L, given Q: {all_lime_prob[i]:.5f}\n\n")

main()  