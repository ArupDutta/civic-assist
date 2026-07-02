import type { Location } from "../types/location";

export function getCurrentLocation(): Promise<Location> {

    return new Promise((resolve, reject) => {

        if (!navigator.geolocation) {

            reject("Geolocation not supported.");

            return;

        }

        navigator.geolocation.getCurrentPosition(

            (position) => {

                resolve({
                    latitude: position.coords.latitude,
                    longitude: position.coords.longitude
                });

            },

            () => reject("Unable to fetch location.")

        );

    });

}