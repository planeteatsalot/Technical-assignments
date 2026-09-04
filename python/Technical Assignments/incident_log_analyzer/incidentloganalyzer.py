def analyze_log(filename): #function for analyizing log file

    counts: dict[str, int] = { #dictionary to store counts of log levels
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    error_messages: list[str] = [] #to store error messages when they occur

    total_entries: int = 0 #counter for total log entries

    with open(filename, "r") as file: #Open the log file in read mode (with closes it w/o manually closing file) ; r is read morde

        for line in file: #taking one line at one time from log file

            line = line.strip() #removing unnecessary spaces from the line

            if line == "": #ignore empty lines
                continue #skip to next iteration

            parts = line.split() #separating the line into parts based on spaces (date, time, level, message)

            if len(parts) < 4: #discard lines with insufficient parts (less than 4 parts)
                continue #next iteration

            level = parts[2] #part 2 is level so getting that part

            message = " ".join(parts[3:]) #joining the rest of the parts for message ; part 3 to end

            if level not in counts: #if level is not in counts dictionary
                continue # #skip to next iteration

            total_entries += 1 #valid entry means increment total entries by 1

            counts[level] += 1 #increment count for corresponding log level

            if level == "ERROR": #store mssage if level is ERROR ; we want to store only error messages
                error_messages.append(message) #add message to the list of error messages

    print("~~~~~~~~~ Log Analysis Results ~~~~~~~~~") #displaying results
    print("Total entries :", total_entries)
    print("INFO          :", counts["INFO"])
    print("WARNING       :", counts["WARNING"])
    print("ERROR         :", counts["ERROR"])

    print("\n~~~~~~~~~ ERROR MESSAGES ~~~~~~~~~") #displaying error messages if any

    if len(error_messages) == 0:
        print("No ERROR messages found in the log file.") #in case no error messages exist
    else:
        for message in error_messages: #display each error message
            print("*", message)

analyze_log("app.log") #calling function to analyze log file ; passing log file name as argument