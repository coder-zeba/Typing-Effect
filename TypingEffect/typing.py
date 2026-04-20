import sys
import time

# declaring the function
def typing_effect(text, delay=0.1):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)


#calling the function
typing_effect("""Watch this, watch this beat goin' hooligan
We pop out, we actin' a fool again (ooh)
Ha-ha-ha-ha-ha-ha-ha-ha-ha-ha-ha-ha-ha-ha-ha, hooligan
Watch this, watch this beat goin' hooligan (ooh)
Why this bassline slappin' so rude?
Drop it lower than chopped and screwed (screwed, screwed, screwed)
Ha-ha-ha-ha-ha-ha-ha-ha-ha-ha-ha-ha-ha-ha-ha, hooligan""")