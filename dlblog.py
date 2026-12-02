# downloadblog.py - EXPERIMENT downloads images off of tumblr blogs

import requests, os, bs4, time, os


#EXPERIMENT: can i download all the iamges from one page of a blog?

url = input ("enter url: ")

foldername = input ("enter folder name: ")
os.makedirs(foldername, exist_ok=True) #makes directory for output
num_downloads = 0
max_downloads = int(input ("enter max downloads (number): "))

r = requests.get(url)
soup = bs4.BeautifulSoup(r.text, 'html.parser')

 # TODO: download page
print(f'downloading page {url}...')
r.raise_for_status()

print(soup.find_all('img'))
imgcount = 0


while not url.endswith('#') and (num_downloads < max_downloads):
   
    # TODO: find url of comic
    img_elem = soup.select('img')
    if img_elem == []:
        print('couldnt find image.')
    else:
        img_url = img_elem[imgcount].get('src')
        # downlaod image
        print(f'downloading image {img_url}...')
        r = requests.get(img_url)
        r.raise_for_status()

    # TODO: download image 
    # TODO: save img to ./aur3l
        img_file = open(os.path.join(foldername, os.path.basename(img_url)), 'wb')
        for chunk in r.iter_content(100000):
            img_file.write(chunk)
        img_file.close()

    # TODO: get prev button url
    #prev_link = soup.select('a[rel="prev"]')[0]
    #url = 'https://xkcd.com' + prev_link.get('href')
    imgcount += 1
    num_downloads += 1
    time.sleep(1) #pauses so dont overload server

print('done!')

